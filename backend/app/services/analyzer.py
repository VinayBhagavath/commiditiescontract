from __future__ import annotations

import asyncio
import logging
import uuid
from datetime import datetime

from sqlalchemy.orm import Session

from app.config import get_settings
from app.models import Contract, Issue, MissingClause
from app.services import llm_client
from app.services.chunker import chunk_by_sections
from app.services.risk_scorer import calculate_risk_score
from app.services.taxonomy_service import (
    get_standard_clauses_for_contract_type,
    get_taxonomy_for_clause_type,
)

logger = logging.getLogger(__name__)

MAX_CHUNKS = 14
MAX_CLAUSE_ANALYSES = 24

_CODE_CAT = {
    "P": "pricing",
    "D": "delivery",
    "C": "credit",
    "T": "termination",
    "F": "force_majeure",
    "L": "legal",
    "S": "structural",
}


def _category_from_issue_code(code: str) -> str:
    if not code or not isinstance(code, str):
        return "structural"
    prefix = code.strip().upper()[:1]
    return _CODE_CAT.get(prefix, "structural")


def _normalize_severity(s: str) -> str:
    u = (s or "MEDIUM").upper()
    if u in ("HIGH", "MEDIUM", "LOW"):
        return u
    return "MEDIUM"


async def analyze_contract(contract_id: str, db: Session) -> None:
    contract = db.get(Contract, contract_id)
    if not contract or not contract.extracted_text:
        return

    contract.status = "processing"
    db.commit()

    text = contract.extracted_text
    user_ct = (contract.contract_type or "other").lower()
    party = contract.party_perspective or "buyer"

    settings = get_settings()
    all_issues: list[dict] = []
    all_clauses: list[dict] = []
    parse_warning: str | None = None
    missing_raw: list = []

    try:
        if not settings.huggingface_api_token:
            raise RuntimeError("No Hugging Face token configured")

        classification = await asyncio.to_thread(llm_client.classify_with_retry, text[:3000])
        contract.classification_data = classification

        eff_ct = (classification.get("contract_type") or user_ct or "other").lower()
        if eff_ct not in (
            "naesb",
            "isda",
            "lease",
            "joa",
            "crude_oil_psa",
            "gas_gathering",
            "other",
        ):
            eff_ct = user_ct

        chunks = chunk_by_sections(text)[:MAX_CHUNKS]
        clause_budget = MAX_CLAUSE_ANALYSES

        for ch in chunks:
            if clause_budget <= 0:
                break
            clauses = await asyncio.to_thread(
                llm_client.extract_clauses_from_chunk,
                ch["text"],
                ch["section"],
                eff_ct,
            )
            for c in clauses:
                if clause_budget <= 0:
                    break
                all_clauses.append(c)
                clause_budget -= 1
                ctype = (c.get("clause_type") or "representations").lower()
                ctext = c.get("text_excerpt") or ""
                if len(ctext) < 20:
                    continue
                tax = get_taxonomy_for_clause_type(ctype, eff_ct)
                found = await asyncio.to_thread(
                    llm_client.detect_issues_llm,
                    ctext,
                    ctype,
                    eff_ct,
                    party,
                    tax,
                )
                for issue in found:
                    all_issues.append({**issue, "_clause_type": ctype})

        found_types = list(
            {((c.get("clause_type") or "").lower()) for c in all_clauses if c.get("clause_type")}
        )
        standards = get_standard_clauses_for_contract_type(eff_ct)
        missing_raw = await asyncio.to_thread(
            llm_client.detect_missing_clauses_llm,
            found_types,
            eff_ct,
            standards,
        )

    except Exception as e:
        logger.exception("Analysis failed for %s", contract_id)
        parse_warning = str(e)
        missing_raw = []
        if not all_issues:
            all_issues = [
                {
                    "issue_code": "CUSTOM-001",
                    "severity": "MEDIUM",
                    "title": "Analysis incomplete",
                    "description": parse_warning or "Could not complete AI analysis.",
                    "clause_text": None,
                    "clause_location": None,
                    "recommendation": "Configure HUGGINGFACE_API_TOKEN and retry, or use Demo mode.",
                    "standard_language": None,
                }
            ]

    missing_list = missing_raw if isinstance(missing_raw, list) else []

    risk = calculate_risk_score(all_issues, missing_list)

    db.query(Issue).filter(Issue.contract_id == contract.id).delete(synchronize_session=False)
    db.query(MissingClause).filter(MissingClause.contract_id == contract.id).delete(
        synchronize_session=False
    )

    for issue in all_issues:
        db.add(
            Issue(
                id=str(uuid.uuid4()),
                contract_id=contract.id,
                issue_code=str(issue.get("issue_code") or "CUSTOM-001")[:20],
                category=_category_from_issue_code(str(issue.get("issue_code") or "")),
                severity=_normalize_severity(str(issue.get("severity") or "MEDIUM")),
                title=str(issue.get("title") or "Issue")[:255],
                description=str(issue.get("description") or ""),
                clause_text=issue.get("clause_text"),
                clause_location=(str(issue.get("clause_location"))[:100] if issue.get("clause_location") else None),
                recommendation=str(issue.get("recommendation") or ""),
                standard_language=issue.get("standard_language"),
            )
        )

    for mc in missing_list:
        db.add(
            MissingClause(
                id=str(uuid.uuid4()),
                contract_id=contract.id,
                clause_name=str(mc.get("clause_name") or "Unknown")[:255],
                category=str(mc.get("category") or "legal")[:50],
                severity=_normalize_severity(str(mc.get("severity") or "MEDIUM")),
                why_needed=str(mc.get("why_needed") or ""),
                recommended_language=mc.get("recommended_language"),
            )
        )

    contract.risk_score = risk
    contract.status = "analyzed"
    contract.analyzed_at = datetime.utcnow()
    if parse_warning and contract.classification_data is None:
        contract.classification_data = {"warning": parse_warning}
    db.commit()
