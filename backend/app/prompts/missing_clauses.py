SYSTEM_PROMPT = """You are a senior energy contracts attorney. Identify missing standard clauses.
Respond with ONLY valid JSON — a JSON array — no markdown."""


def build_missing_clauses_prompt(
    found_clause_types: list[str],
    contract_type: str,
    standard_clauses: list[dict],
) -> str:
    found = ", ".join(found_clause_types) if found_clause_types else "(none identified)"
    standards = "\n".join(
        [f"- {c['name']} ({c['clause_type']}, required={c.get('required', False)}): standard element" for c in standard_clauses]
    )

    return f"""You analyzed a {contract_type} contract and found these clause types:
{found}

The standard clauses expected in a {contract_type} contract are:
{standards}

Identify which standard clauses are MISSING from this contract.
For each missing clause, return a JSON array:
[
  {{
    "clause_name": "Name of the missing clause",
    "category": "pricing | delivery | credit | termination | force_majeure | legal | structural",
    "severity": "HIGH | MEDIUM | LOW",
    "why_needed": "2-3 sentence explanation of why this clause is important",
    "recommended_language": "A 2-4 sentence example of standard language for this clause"
  }}
]

Only flag clauses that are truly missing and important for this contract type.
Do not flag clauses that would be unusual for a {contract_type}."""
