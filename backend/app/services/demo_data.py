"""Pre-computed demo reports (no LLM)."""

DEMO_CONTRACTS = [
    {
        "id": "demo-1",
        "name": "Wellspring Energy - NAESB Gas Purchase Contract",
        "type": "naesb",
        "description": "Sample NAESB-style base contract with intentional risk patterns for training demos.",
    },
    {
        "id": "demo-2",
        "name": "Permian Basin Oil & Gas Lease — Davis Ranch",
        "type": "lease",
        "description": "Illustrative lease with royalty, HBP, and indemnity stress cases.",
    },
    {
        "id": "demo-3",
        "name": "CrossBorder Trading — ISDA Schedule",
        "type": "isda",
        "description": "ISDA schedule excerpt highlighting credit and termination gaps.",
    },
]


def _demo_body_text(which: str) -> str:
    samples = {
        "demo-1": """ARTICLE I - DEFINITIONS
"Contract Quantity" shall be determined from time to time by the parties.
"Delivery Point" means such point(s) as the parties may mutually agree.

ARTICLE IV - ROYALTY AND VALUATION
Royalty shall be calculated based on the wellhead value of gas at the meter.

ARTICLE VII - CREDIT
No collateral, letter of credit, or adequate assurance provisions are included.

ARTICLE X - FORCE MAJEURE
Neither party shall be liable for failure to perform due to acts of God or war only.

ARTICLE XI - TERMINATION
Early termination damages are not elected. Parties may terminate on 30 days notice.
""",
        "demo-2": """1. ROYALTY
Lessee may deduct post-production costs including gathering, processing, and marketing without limitation.

2. HELD BY PRODUCTION
The lease shall remain in effect so long as any well produces or is capable of production in paying quantities, with no minimum production threshold.

3. INDEMNITY
Lessor shall indemnify Operator for all claims arising from operations. Operator has no reciprocal indemnity.

4. INSURANCE
No insurance requirements are stated for Operator.

5. TERM AND RENEWAL
Section 5 provides a primary term of three years. Section 12 states the lease automatically renews for successive one-year periods without a new agreement.
""",
        "demo-3": """SCHEDULE TO THE ISDA MASTER AGREEMENT

PART 3 — TERMINATION PROVISIONS
Events of Default shall be limited to failure to pay and bankruptcy. No merger event or credit event triggers.

PART 4 — SETOFF
The parties do not elect setoff rights.

PART 5 — FORCE MAJEURE
If a Force Majeure Event occurs, neither party shall be required to make any payment until the event ends.

PART 6 — NETTING
Close-out netting is not elected for physical transactions.
""",
    }
    return samples.get(which, "Sample contract text for demonstration.")


def build_demo_report(demo_id: str) -> dict:
    issues_map = {
        "demo-1": [
            ("P-001", "pricing", "HIGH", "Royalty based on wellhead value, not point of sale", "Royalty is tied to wellhead valuation, which may exclude downstream adjustments favorable to the buyer.", "Royalty shall be calculated based on the wellhead value", "Article IV", "Rebase royalty on point-of-sale proceeds net of allowable deductions only as defined.", "Royalty shall be calculated based on the gross proceeds received at the point of sale."),
            ("D-001", "delivery", "HIGH", "Delivery Point defined as mutually agreed", "Delivery location is not tied to a specific pipeline or meter.", "Delivery Point means such point(s) as the parties may mutually agree", "Article I", "Specify pipeline, interconnect, and meter ID for delivery.", "Delivery shall occur at the interconnection at [Pipeline] Meter #[]."),
            ("C-001", "credit", "HIGH", "No credit support or collateral provisions", "No CSA, LC, or adequate assurance mechanics.", "No collateral, letter of credit", "Article VII", "Add credit support thresholds and adequate assurance rights.", "Upon reasonable credit concern, party may demand collateral or assurance within [10] days."),
            ("F-001", "force_majeure", "HIGH", "Force majeure limited to acts of God and war", "Omits cyber, pandemic, sanctions, and regulatory disruption.", "acts of God or war only", "Article X", "Expand FM events and exclude payment excuses.", "Force Majeure includes cyber incidents, pandemics, and sanctions; payment obligations continue."),
            ("T-002", "termination", "HIGH", "Early Termination Damages not elected", "NAESB-style ETD not specified exposing remedy gaps.", "Early termination damages are not elected", "Article XI", "Elect cover or spot price standard and ETD methodology.", "Early Termination Damages shall be calculated per Base Contract Section 10.3."),
            ("L-004", "legal", "LOW", "Confidentiality not addressed", "No confidentiality carve-outs or obligations.", "", "Preamble", "Add mutual confidentiality with standard exceptions.", "Each party shall keep confidential all non-public commercial terms."),
            ("S-001", "structural", "HIGH", "Contract Quantity used but not defined", "Key commercial term left undefined.", "Contract Quantity shall be determined from time to time", "Article I", "Define Contract Quantity with nomination and tolerance mechanics.", '"Contract Quantity" means [X] MMBtu per day with +/- [Y]% tolerance.'),
        ],
        "demo-2": [
            ("P-004", "pricing", "HIGH", "Post-production costs deductible without cap", "Broad deductions may reduce royalty value.", "deduct post-production costs including gathering", "Section 1", "Cap or define allowable post-production deductions.", "Post-production costs shall not exceed [X]% of proceeds or as allowed by statute."),
            ("T-001", "termination", "HIGH", "HBP with no minimum production threshold", "Lease may be held indefinitely with minimal production.", "no minimum production threshold", "Section 2", "Add minimum production tests and shut-in limits.", "Held by production requires average production of at least [X] per lease year."),
            ("L-006", "legal", "MEDIUM", "One-sided indemnification", "Only lessor indemnifies; lessee lacks reciprocal protection.", "Lessor shall indemnify Operator", "Section 3", "Mutual indemnities with carve-outs for gross negligence.", "Each party indemnifies the other for claims arising from its willful misconduct or gross negligence."),
            ("L-008", "legal", "MEDIUM", "No insurance requirements for operator", "Operational risk uninsured to lessor detriment.", "No insurance requirements", "Section 4", "Require GL, control of well, and excess liability limits.", "Operator shall maintain insurance with limits not less than $[X] per occurrence."),
            ("F-001", "force_majeure", "HIGH", "No force majeure clause at all", "Parties lack relief for disruptions.", "", "N/A", "Add FM covering operations and regulatory change; preserve payment.", "Neither party liable for delay due to FM events defined herein; royalties continue where applicable."),
            ("S-004", "structural", "HIGH", "Section 5 and Section 12 contradict on renewal", "Conflicting term vs renewal language creates ambiguity.", "Section 5... Section 12", "Sections 5 and 12", "Harmonize primary term and renewal; single controlling provision.", "Upon expiration of primary term, lease continues only if [conditions]."),
        ],
        "demo-3": [
            ("C-004", "credit", "HIGH", "No cross-default to other agreements", "Exposure across master agreements not linked.", "Events of Default shall be limited", "Part 3", "Add cross-default to specified credit support and affiliates.", "Default includes cross-default under any Specified Agreement after cure period."),
            ("C-002", "credit", "HIGH", "No adequate assurance of performance clause", "Cannot demand assurances on credit deterioration.", "", "Part 3", "Import ISDA adequate assurance / Transfer provisions.", "A party may require assurance upon reasonable credit concern."),
            ("T-003", "termination", "MEDIUM", "Events of Default missing merger and credit events", "Narrow default triggers leave gaps.", "limited to failure to pay and bankruptcy", "Part 3", "Add merger, credit event, and misrepresentation defaults.", "Additional Events of Default include merger without assumption and material misrepresentation."),
            ("T-005", "termination", "MEDIUM", "No setoff rights elected", "Close-out setoff not available.", "do not elect setoff", "Part 4", "Elect close-out setoff under governing law.", "Setoff Amounts shall be applied in accordance with Section 6(e)."),
            ("F-005", "force_majeure", "HIGH", "FM appears to excuse payment obligations", "Payment suspension is atypical and dangerous.", "not be required to make any payment", "Part 5", "Clarify FM does not excuse payment for delivered obligations.", "Force Majeure shall not excuse payment for obligations accrued prior to FM."),
            ("P-006", "pricing", "MEDIUM", "Netting not elected", "Settlement risk across transactions increases.", "Close-out netting is not elected", "Part 6", "Elect multibranch netting where appropriate.", "The parties elect close-out netting under the Master Agreement."),
        ],
    }
    missing_map = {
        "demo-1": [
            ("Audit rights", "legal", "HIGH", "Audit rights allow verification of volumes and pricing.", "Each party may audit relevant measurement and billing records annually."),
            ("Limitation of liability", "legal", "MEDIUM", "Caps consequential damages and defines liability.", "Except for fraud or indemnified claims, neither party is liable for consequential damages."),
            ("Sanctions clause", "legal", "HIGH", "Ensures compliance with trade sanctions.", "Each party represents it is not a sanctioned party and will comply with applicable sanctions laws."),
        ],
        "demo-2": [
            ("Environmental compliance warranty", "legal", "HIGH", "Allocates environmental liability and compliance.", "Operator warrants compliance with environmental laws and prompt remediation of releases."),
            ("Regulatory compliance", "legal", "MEDIUM", "Addresses agency reporting and rule changes.", "Lessee shall comply with all applicable oil and gas conservation rules."),
            ("Assignment restrictions", "structural", "MEDIUM", "Controls change of control and assignability.", "Neither party may assign without consent, except to an affiliate with credit support."),
        ],
        "demo-3": [
            ("Cross-agreement netting", "credit", "HIGH", "Aligns exposure across related agreements.", "Close-out netting applies across all Transactions under this and related master agreements."),
            ("Mark-to-market margining", "credit", "HIGH", "Supports variation margin for in-the-money exposure.", "Credit Support Annex applies with daily margin calls above Threshold."),
            ("Sanctions provision", "legal", "HIGH", "Mitigates sanctions and embargo risk.", "Sanctions Event triggers additional termination and mitigation rights as set forth in the Schedule."),
        ],
    }

    rows = issues_map.get(demo_id, [])
    miss = missing_map.get(demo_id, [])

    issues = []
    for code, cat, sev, title, desc, clause, loc, rec, std in rows:
        issues.append(
            {
                "id": f"{demo_id}-issue-{code}",
                "issue_code": code,
                "category": cat,
                "severity": sev,
                "title": title,
                "description": desc,
                "clause_text": clause or None,
                "clause_location": loc,
                "recommendation": rec,
                "standard_language": std,
            }
        )

    missing = []
    for name, cat, sev, why, lang in miss:
        missing.append(
            {
                "id": f"{demo_id}-miss-{name[:8]}",
                "clause_name": name,
                "category": cat,
                "severity": sev,
                "why_needed": why,
                "recommended_language": lang,
            }
        )

    meta = next((d for d in DEMO_CONTRACTS if d["id"] == demo_id), DEMO_CONTRACTS[0])
    from app.services.risk_scorer import calculate_risk_score

    risk = calculate_risk_score(issues, missing)

    contract = {
        "id": demo_id,
        "filename": meta["name"] + ".txt",
        "file_type": "txt",
        "contract_type": meta["type"],
        "party_perspective": "buyer",
        "extracted_text": _demo_body_text(demo_id),
        "classification_data": {
            "contract_type": meta["type"],
            "contract_title": meta["name"],
            "parties": [{"name": "Demo Party A", "role": "buyer"}, {"name": "Demo Party B", "role": "seller"}],
            "governing_law": "Delaware",
            "effective_date": "2024-01-01",
            "key_commodity": "natural_gas" if demo_id == "demo-1" else "crude_oil" if demo_id == "demo-2" else "other",
        },
        "status": "analyzed",
        "risk_score": risk,
        "created_at": "2024-06-01T12:00:00",
        "analyzed_at": "2024-06-01T12:05:00",
    }

    high = sum(1 for i in issues if i["severity"] == "HIGH")
    med = sum(1 for i in issues if i["severity"] == "MEDIUM")
    low = sum(1 for i in issues if i["severity"] == "LOW")

    return {
        "contract": contract,
        "issues": issues,
        "missing_clauses": missing,
        "counts": {"critical": high, "warnings": med, "info": low},
    }
