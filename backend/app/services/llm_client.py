from __future__ import annotations

import json
import logging
import re
from typing import Any

from huggingface_hub import InferenceClient

from app.config import get_settings
from app.prompts.classify import SYSTEM_PROMPT as CLASSIFY_SYSTEM, build_classify_prompt
from app.prompts.detect_issues import SYSTEM_PROMPT as ISSUE_SYSTEM, build_issue_detection_prompt
from app.prompts.extract_clauses import SYSTEM_PROMPT as EXTRACT_SYSTEM, build_extract_clauses_prompt
from app.prompts.missing_clauses import SYSTEM_PROMPT as MISSING_SYSTEM, build_missing_clauses_prompt

logger = logging.getLogger(__name__)


def _strip_code_fence(text: str) -> str:
    text = text.strip()
    if text.startswith("```"):
        text = re.sub(r"^```(?:json)?\s*", "", text, flags=re.IGNORECASE)
        text = re.sub(r"\s*```\s*$", "", text)
    return text.strip()


def _parse_json_loose(raw: str) -> Any:
    raw = _strip_code_fence(raw)
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        pass
    for opener, closer in (("{", "}"), ("[", "]")):
        start = raw.find(opener)
        end = raw.rfind(closer)
        if start != -1 and end > start:
            try:
                return json.loads(raw[start : end + 1])
            except json.JSONDecodeError:
                continue
    raise json.JSONDecodeError("Could not parse JSON from model output", raw, 0)


def _chat(messages: list[dict[str, str]], max_tokens: int = 2048) -> str:
    settings = get_settings()
    if not settings.huggingface_api_token:
        raise RuntimeError(
            "Hugging Face API token not set. Set HUGGINGFACE_API_TOKEN in .env for live analysis."
        )
    client = InferenceClient(
        model=settings.hf_model_id,
        token=settings.huggingface_api_token,
    )
    out = client.chat_completion(
        messages=messages,
        max_tokens=max_tokens,
        temperature=0.2,
    )
    choice = out.choices[0]
    msg = choice.message
    content = msg.content if hasattr(msg, "content") else msg.get("content", "")
    if isinstance(content, list):
        return "".join(str(p) for p in content)
    return str(content or "")


def classify_contract(text_excerpt: str) -> dict:
    user = build_classify_prompt(text_excerpt)
    raw = _chat(
        [
            {"role": "system", "content": CLASSIFY_SYSTEM},
            {"role": "user", "content": user},
        ],
        max_tokens=1024,
    )
    return _parse_json_loose(raw)


def extract_clauses_from_chunk(section_text: str, section_heading: str, contract_type: str) -> list[dict]:
    user = build_extract_clauses_prompt(section_text, section_heading, contract_type)
    raw = _chat(
        [
            {"role": "system", "content": EXTRACT_SYSTEM},
            {"role": "user", "content": user},
        ],
        max_tokens=2048,
    )
    data = _parse_json_loose(raw)
    if isinstance(data, dict) and "clauses" in data:
        data = data["clauses"]
    if not isinstance(data, list):
        return []
    return [x for x in data if isinstance(x, dict) and x.get("text_excerpt")]


def detect_issues_llm(
    clause_text: str,
    clause_type: str,
    contract_type: str,
    party_perspective: str,
    relevant_issues: list[dict],
) -> list[dict]:
    user = build_issue_detection_prompt(
        clause_text, clause_type, contract_type, party_perspective, relevant_issues
    )
    raw = _chat(
        [
            {"role": "system", "content": ISSUE_SYSTEM},
            {"role": "user", "content": user},
        ],
        max_tokens=2048,
    )
    data = _parse_json_loose(raw)
    if isinstance(data, dict) and "issues" in data:
        data = data["issues"]
    if not isinstance(data, list):
        return []
    return [x for x in data if isinstance(x, dict)]


def detect_missing_clauses_llm(
    found_clause_types: list[str],
    contract_type: str,
    standard_clauses: list[dict],
) -> list[dict]:
    user = build_missing_clauses_prompt(found_clause_types, contract_type, standard_clauses)
    raw = _chat(
        [
            {"role": "system", "content": MISSING_SYSTEM},
            {"role": "user", "content": user},
        ],
        max_tokens=2048,
    )
    data = _parse_json_loose(raw)
    if isinstance(data, dict) and "missing" in data:
        data = data["missing"]
    if not isinstance(data, list):
        return []
    return [x for x in data if isinstance(x, dict)]


def classify_with_retry(text_excerpt: str) -> dict:
    try:
        return classify_contract(text_excerpt)
    except Exception as e:
        logger.warning("classify retry: %s", e)
        try:
            return classify_contract(text_excerpt + "\n\nReturn only minified JSON.")
        except Exception as e2:
            logger.exception("classify failed")
            return {
                "contract_type": "other",
                "parties": [],
                "effective_date": None,
                "governing_law": None,
                "key_commodity": "other",
                "contract_title": "Unknown",
                "parse_warning": str(e2),
            }
