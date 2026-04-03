import json
from pathlib import Path

from fastapi import APIRouter

router = APIRouter(prefix="/api/taxonomy", tags=["taxonomy"])
_TAX = Path(__file__).resolve().parent.parent / "taxonomy"


@router.get("/issues")
def get_issues_taxonomy():
    with open(_TAX / "issues.json", encoding="utf-8") as f:
        return json.load(f)


@router.get("/clauses")
def get_standard_clauses():
    with open(_TAX / "standard_clauses.json", encoding="utf-8") as f:
        return json.load(f)
