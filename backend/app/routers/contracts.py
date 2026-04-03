from __future__ import annotations

import os
import uuid
from pathlib import Path

from fastapi import APIRouter, Depends, File, Form, HTTPException, Request, UploadFile
from sqlalchemy.orm import Session

from app.config import get_settings
from app.database import get_db
from app.models import Contract, Issue, MissingClause
from app.schemas.contract import (
    AnalysisReport,
    ContractDetail,
    ContractSummary,
    ContractUploadResponse,
    ReportIssue,
    ReportMissingClause,
)
from app.services import analyzer
from app.services.parser import extract_text
from app.services.rate_limit import check_rate_limit

router = APIRouter(prefix="/api/contracts", tags=["contracts"])

MAX_UPLOAD_BYTES = 50 * 1024 * 1024
ALLOWED = {".pdf", ".docx", ".txt"}


def _client_ip(request: Request) -> str:
    return request.client.host if request.client else "unknown"


def _ext(name: str) -> str:
    return Path(name).suffix.lower()


@router.post("/upload", response_model=ContractUploadResponse)
async def upload_contract(
    request: Request,
    file: UploadFile = File(...),
    contract_type: str = Form(...),
    party_perspective: str = Form(...),
    db: Session = Depends(get_db),
):
    settings = get_settings()
    ip = _client_ip(request)
    if not check_rate_limit(ip, settings.rate_limit_analyses_per_hour):
        raise HTTPException(status_code=429, detail="Rate limit exceeded. Try again later.")

    if not file.filename:
        raise HTTPException(status_code=400, detail="Filename required")

    ext = _ext(file.filename)
    if ext not in ALLOWED:
        raise HTTPException(status_code=400, detail=f"Unsupported type. Allowed: {ALLOWED}")

    data = await file.read()
    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=400, detail="File exceeds 50MB limit")

    storage = Path(settings.file_storage_path)
    cid = str(uuid.uuid4())
    sub = storage / cid
    sub.mkdir(parents=True, exist_ok=True)
    safe_name = Path(file.filename).name.replace("..", "_")
    fpath = sub / safe_name
    fpath.write_bytes(data)

    ft = ext.lstrip(".")
    try:
        text = extract_text(str(fpath), ft)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Could not parse file: {e}") from e

    contract = Contract(
        id=cid,
        filename=safe_name,
        file_path=str(fpath),
        file_type=ft,
        contract_type=contract_type.lower().replace(" ", "_")[:50],
        party_perspective=party_perspective[:50],
        extracted_text=text,
        status="uploaded",
    )
    db.add(contract)
    db.commit()

    await analyzer.analyze_contract(cid, db)

    return ContractUploadResponse(
        contract_id=cid,
        redirect_url=f"/report/{cid}",
        status="analyzed",
    )


@router.get("", response_model=list[ContractSummary])
def list_contracts(db: Session = Depends(get_db)):
    rows = db.query(Contract).order_by(Contract.created_at.desc()).limit(100).all()
    return rows


@router.get("/{contract_id}", response_model=ContractDetail)
def get_contract(contract_id: str, db: Session = Depends(get_db)):
    c = db.get(Contract, contract_id)
    if not c:
        raise HTTPException(status_code=404, detail="Contract not found")
    return c


@router.get("/{contract_id}/report", response_model=AnalysisReport)
def get_report(contract_id: str, db: Session = Depends(get_db)):
    c = db.get(Contract, contract_id)
    if not c:
        raise HTTPException(status_code=404, detail="Contract not found")
    issues = db.query(Issue).filter(Issue.contract_id == contract_id).all()
    missing = db.query(MissingClause).filter(MissingClause.contract_id == contract_id).all()

    high = sum(1 for i in issues if i.severity == "HIGH")
    med = sum(1 for i in issues if i.severity == "MEDIUM")
    low = sum(1 for i in issues if i.severity == "LOW")

    return AnalysisReport(
        contract=ContractDetail.model_validate(c),
        issues=[ReportIssue.model_validate(i) for i in issues],
        missing_clauses=[ReportMissingClause.model_validate(m) for m in missing],
        counts={"critical": high, "warnings": med, "info": low},
    )


@router.delete("/{contract_id}")
def delete_contract(contract_id: str, db: Session = Depends(get_db)):
    c = db.get(Contract, contract_id)
    if not c:
        raise HTTPException(status_code=404, detail="Contract not found")
    fp = c.file_path
    db.delete(c)
    db.commit()
    try:
        if fp and os.path.isfile(fp):
            os.remove(fp)
            parent = Path(fp).parent
            if parent.is_dir() and not any(parent.iterdir()):
                parent.rmdir()
    except OSError:
        pass
    return {"ok": True}
