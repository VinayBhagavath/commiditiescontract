def calculate_risk_score(issues: list, missing_clauses: list) -> int:
    """Calculate 1-100 risk score. 100 = no issues, 1 = critical."""
    score = 100

    for issue in issues:
        sev = getattr(issue, "severity", None) or issue.get("severity", "")
        if sev == "HIGH":
            score -= 8
        elif sev == "MEDIUM":
            score -= 4
        elif sev == "LOW":
            score -= 2

    for clause in missing_clauses:
        sev = getattr(clause, "severity", None) or clause.get("severity", "")
        if sev == "HIGH":
            score -= 6
        elif sev == "MEDIUM":
            score -= 3
        elif sev == "LOW":
            score -= 1

    return max(1, min(100, score))
