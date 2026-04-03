SYSTEM_PROMPT = """You are analyzing oil & gas commodity contracts. Extract clause-like segments from the section.
Respond with ONLY a valid JSON array — no markdown, no explanation."""

CLAUSE_TYPES = """royalty, pricing, delivery, quantity, performance_obligation, credit_support,
termination, default, force_majeure, indemnification, limitation_of_liability,
governing_law, dispute_resolution, confidentiality, audit_rights, insurance,
representations, defined_terms, amendments, entire_agreement, notices, sanctions, payment"""


def build_extract_clauses_prompt(section_text: str, section_heading: str, contract_type: str) -> str:
    return f"""CONTRACT TYPE (hint): {contract_type}
SECTION HEADING: {section_heading}

SECTION TEXT:
\"\"\"
{section_text[:6000]}
\"\"\"

Identify clause categories present. For each distinct clause, return one object in a JSON array:
[
  {{"clause_type": "one of: {CLAUSE_TYPES}", "text_excerpt": "verbatim excerpt up to 1200 chars", "section_reference": "{section_heading}"}}
]

If the section is boilerplate with no substantive clause, return [].
Minimum 0, maximum 8 objects. Use only the listed clause_type values."""
