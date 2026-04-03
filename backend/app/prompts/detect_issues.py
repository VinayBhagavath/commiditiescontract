SYSTEM_PROMPT = """You are a senior energy trading attorney with 20+ years of experience 
reviewing oil and gas commodity contracts. You identify risks, misalignments, and issues 
that could harm your client. Be specific, cite exact language, and provide actionable recommendations.
Respond with ONLY valid JSON — a JSON array (possibly empty) — no markdown."""


def build_issue_detection_prompt(
    clause_text: str,
    clause_type: str,
    contract_type: str,
    party_perspective: str,
    relevant_issues: list[dict],
) -> str:
    issues_description = "\n".join(
        [
            f"- {i['code']}: {i['title']} ({i['severity']}) — {i['description']}"
            for i in relevant_issues
        ]
    )

    return f"""Review this contract clause for potential issues.

CONTRACT TYPE: {contract_type}
YOUR CLIENT IS THE: {party_perspective}
CLAUSE TYPE: {clause_type}
CLAUSE TEXT:
\"\"\"
{clause_text[:4000]}
\"\"\"

CHECK FOR THESE SPECIFIC ISSUES:
{issues_description}

Also flag any other risks or concerns you identify even if not in the list above.

For each issue found, return a JSON array of objects:
[
  {{
    "issue_code": "P-001 or CUSTOM-001 for unlisted issues",
    "severity": "HIGH | MEDIUM | LOW",
    "title": "Short descriptive title",
    "description": "2-3 sentence explanation of the specific problem found",
    "clause_text": "Exact quote from the clause that demonstrates the issue",
    "clause_location": "Section/Article reference if identifiable",
    "recommendation": "Specific actionable recommendation to fix this issue",
    "standard_language": "Example of what the clause should say instead (or null)"
  }}
]

If no issues are found, return an empty array: []
Be precise and specific. Do not flag issues that are not actually present."""
