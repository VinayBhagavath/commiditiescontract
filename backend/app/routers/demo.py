from fastapi import APIRouter, HTTPException

from app.services.demo_data import DEMO_CONTRACTS, build_demo_report

router = APIRouter(prefix="/api/demo", tags=["demo"])


@router.get("/contracts")
def list_demo_contracts():
    return DEMO_CONTRACTS


@router.get("/contracts/{demo_id}/report")
def demo_report(demo_id: str):
    valid = {d["id"] for d in DEMO_CONTRACTS}
    if demo_id not in valid:
        raise HTTPException(status_code=404, detail="Unknown demo contract")
    return build_demo_report(demo_id)
