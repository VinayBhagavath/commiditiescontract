import json
from functools import lru_cache
from pathlib import Path

_TAX_DIR = Path(__file__).resolve().parent.parent / "taxonomy"


@lru_cache
def _issues_data() -> dict:
    with open(_TAX_DIR / "issues.json", encoding="utf-8") as f:
        return json.load(f)


@lru_cache
def _standard_clauses_data() -> dict:
    with open(_TAX_DIR / "standard_clauses.json", encoding="utf-8") as f:
        return json.load(f)


def get_all_issues_flat() -> list[dict]:
    out: list[dict] = []
    for cat in _issues_data().get("categories", []):
        cid = cat["id"]
        for issue in cat.get("issues", []):
            row = {**issue, "category_id": cid}
            out.append(row)
    return out


def get_taxonomy_for_clause_type(clause_type: str, contract_type: str) -> list[dict]:
    """Return issue definitions relevant to this clause and contract type."""
    relevant: list[dict] = []
    ct = (contract_type or "other").lower()
    for issue in get_all_issues_flat():
        types_ok = ct in issue.get("applicable_contract_types", []) or "other" in issue.get(
            "applicable_contract_types", []
        )
        clauses = issue.get("applicable_clause_types", [])
        clause_ok = clause_type in clauses or not clauses
        if types_ok and clause_ok:
            relevant.append(
                {
                    "code": issue["code"],
                    "title": issue["title"],
                    "severity": issue["severity"],
                    "description": issue["description"],
                }
            )
    if not relevant:
        return [
            {
                "code": i["code"],
                "title": i["title"],
                "severity": i["severity"],
                "description": i["description"],
            }
            for i in get_all_issues_flat()[:15]
        ]
    return relevant[:25]


def get_standard_clauses_for_contract_type(contract_type: str) -> list[dict]:
    data = _standard_clauses_data()
    key = (contract_type or "other").lower()
    return data.get(key, data.get("other", []))
