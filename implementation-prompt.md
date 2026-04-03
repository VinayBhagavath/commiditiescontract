# ClauseGuard Implementation Prompt

> Give this entire prompt to an AI coding agent (Cursor, Windsurf, Lovable, Bolt, Replit Agent, etc.) to build the full application.

---

## INSTRUCTIONS

Build a full-stack web application called **ClauseGuard** — an AI-powered oil & gas commodity contract analyzer. Users upload PDF/DOCX/TXT contracts and receive an automated analysis identifying risks, missing clauses, and deviations from industry standards.

Read the complete project specification at `/home/user/workspace/oil-gas-contract-scanner-plan.md` for full context on the problem domain, issue taxonomy, and architecture. Below are the implementation-specific instructions.

---

## TECH STACK (Use exactly these)

### Frontend
- **Next.js 15** with App Router and TypeScript
- **Tailwind CSS** + **shadcn/ui** components
- **Zustand** for client state
- **react-dropzone** for file upload
- **framer-motion** for animations

### Backend
- **FastAPI** (Python 3.12+)
- **SQLAlchemy** + **Alembic** for PostgreSQL ORM
- **PyMuPDF** (`fitz`) for PDF text extraction
- **python-docx** for DOCX parsing
- **OpenAI Python SDK** (use `gpt-4o` model) for contract analysis
- **Pydantic v2** for all request/response models
- **python-multipart** for file uploads
- **boto3** or local filesystem for file storage

### Database
- **PostgreSQL** (use SQLite for local dev if needed)
- **Redis** (optional — for production job queue; skip for MVP and use synchronous analysis)

---

## PROJECT STRUCTURE

```
clauseguard/
├── frontend/                   # Next.js app
│   ├── app/
│   │   ├── layout.tsx
│   │   ├── page.tsx           # Landing page
│   │   ├── upload/
│   │   │   └── page.tsx       # Upload contract page
│   │   ├── report/
│   │   │   └── [id]/
│   │   │       └── page.tsx   # Analysis report page
│   │   ├── dashboard/
│   │   │   └── page.tsx       # Contract history
│   │   └── demo/
│   │       └── page.tsx       # Demo with sample contracts
│   ├── components/
│   │   ├── ui/                # shadcn components
│   │   ├── FileUpload.tsx
│   │   ├── RiskScore.tsx
│   │   ├── IssueCard.tsx
│   │   ├── IssueBadge.tsx
│   │   ├── ContractViewer.tsx
│   │   ├── MissingClauseCard.tsx
│   │   ├── AnalysisProgress.tsx
│   │   └── Navbar.tsx
│   ├── lib/
│   │   ├── api.ts             # API client
│   │   └── store.ts           # Zustand store
│   ├── package.json
│   ├── tailwind.config.ts
│   └── tsconfig.json
│
├── backend/                    # FastAPI app
│   ├── app/
│   │   ├── main.py            # FastAPI app entry point
│   │   ├── config.py          # Settings / env vars
│   │   ├── database.py        # SQLAlchemy setup
│   │   ├── models/
│   │   │   ├── contract.py    # SQLAlchemy models
│   │   │   └── issue.py
│   │   ├── schemas/
│   │   │   ├── contract.py    # Pydantic schemas
│   │   │   └── issue.py
│   │   ├── routers/
│   │   │   ├── contracts.py   # Contract CRUD + upload
│   │   │   ├── analysis.py    # Analysis endpoints
│   │   │   └── demo.py        # Demo contract endpoints
│   │   ├── services/
│   │   │   ├── parser.py      # PDF/DOCX text extraction
│   │   │   ├── analyzer.py    # AI analysis pipeline
│   │   │   ├── chunker.py     # Section-based text chunking
│   │   │   ├── llm_client.py  # OpenAI API wrapper
│   │   │   └── risk_scorer.py # Risk score calculation
│   │   ├── prompts/
│   │   │   ├── classify.py    # Contract classification prompt
│   │   │   ├── extract_clauses.py
│   │   │   ├── detect_issues.py
│   │   │   └── missing_clauses.py
│   │   └── taxonomy/
│   │       ├── issues.json    # Full issue taxonomy (see plan doc)
│   │       └── standard_clauses.json
│   ├── alembic/
│   ├── requirements.txt
│   └── Dockerfile
│
├── docker-compose.yml
└── README.md
```

---

## IMPLEMENTATION DETAILS

### 1. Landing Page (`/`)

Design a dark-themed landing page with:
- Hero section: "AI-Powered Contract Analysis for Oil & Gas" with a subheading explaining the value
- Three feature cards: "Identify Risks" (shield icon), "Detect Missing Clauses" (search icon), "Get Recommendations" (lightbulb icon)
- Large CTA button: "Analyze a Contract" → links to /upload
- Secondary CTA: "Try Demo" → links to /demo
- Footer with basic links

Color scheme:
- Background: slate-950 (#020617)
- Primary accent: emerald-500 (#10b981)
- Cards: slate-900 (#0f172a) with slate-800 borders
- Text: slate-100 for headings, slate-400 for body
- Severity colors: red-500 for HIGH, amber-500 for MEDIUM, blue-500 for LOW

### 2. Upload Page (`/upload`)

- Full-page centered layout
- Drag-and-drop zone using react-dropzone (accepts .pdf, .docx, .txt, max 50MB)
- After file selected, show:
  - Contract Type dropdown: "NAESB Gas Contract", "ISDA Master Agreement", "Oil & Gas Lease", "Joint Operating Agreement", "Crude Oil PSA", "Other"
  - Party Perspective dropdown: "Buyer / Lessee", "Seller / Lessor", "Operator", "Non-Operator", "Investor"
  - "Analyze Contract" button
- On submit: POST file + metadata to `/api/contracts/upload`
- Show animated progress indicator with stages:
  1. "Uploading document..." (file upload)
  2. "Extracting text..." (parsing)
  3. "Classifying contract type..." (LLM pass 1)
  4. "Scanning for issues..." (LLM pass 2)
  5. "Generating report..." (final assembly)
- When done, redirect to `/report/[contract_id]`

### 3. Analysis Report Page (`/report/[id]`)

This is the most important page. Layout:

**Top Section — Summary Bar**
- Left: Large circular risk score (animated fill, color-coded: green ≥70, yellow 40-69, red <40)
- Center: Issue count pills: "X Critical" (red), "Y Warnings" (amber), "Z Info" (blue)
- Right: Contract metadata (type, parties, date, governing law)
- Below: "Export PDF" and "Share" buttons

**Main Content — Two Column Layout**
- Left column (60%): Issue list
  - Filter tabs: "All", "High", "Medium", "Low"
  - Category filter chips: "Pricing", "Delivery", "Credit", "Termination", "Force Majeure", "Legal", "Structural"
  - Each issue as an expandable card:
    - Header: severity badge + issue title + category tag
    - Collapsed: 2-line description preview
    - Expanded: full description, quoted clause text (in monospace with highlight), AI recommendation, suggested standard language (copyable)
- Right column (40%): Contract text viewer
  - Scrollable plain text of the extracted contract
  - Issue highlights in the text (click an issue card → scroll to and highlight the relevant text)
  - Color-coded highlights matching severity

**Bottom Section — Missing Clauses**
- Grid of cards for each missing clause
- Each card: clause name, severity, explanation of why it's needed, expandable recommended language

### 4. Demo Page (`/demo`)

- Pre-loaded with 3 sample contracts (hardcoded or stored in DB at startup)
- Each shows: contract name, type, a brief description, and a "View Analysis" button
- Clicking "View Analysis" → shows the same report page UI with pre-computed results
- For the demo, generate realistic mock analysis data (do NOT call the LLM):

**Demo Contract 1: "Wellspring Energy — NAESB Gas Purchase Contract"**
Issues to mock:
- P-001 HIGH: Royalty based on wellhead value, not point of sale
- D-001 HIGH: Delivery Point defined as "as mutually agreed" with no specifics
- C-001 HIGH: No credit support or collateral provisions
- F-001 HIGH: Force majeure limited to "acts of God and war" — no modern risks
- T-002 HIGH: Early Termination Damages not elected
- L-004 LOW: Confidentiality not addressed
- S-001 HIGH: Term "Contract Quantity" used but not defined
Missing: Audit rights, Limitation of liability, Sanctions clause

**Demo Contract 2: "Permian Basin Oil & Gas Lease — Davis Ranch"**
Issues to mock:
- P-004 HIGH: Post-production costs deductible without cap
- T-001 HIGH: HBP clause with no minimum production threshold
- L-006 MEDIUM: One-sided indemnification (only lessor indemnifies)
- L-008 MEDIUM: No insurance requirements for operator
- F-001 HIGH: No force majeure clause at all
- S-004 HIGH: Section 5 (term) and Section 12 (renewal) contradict each other
Missing: Environmental compliance warranty, Regulatory compliance, Assignment restrictions

**Demo Contract 3: "CrossBorder Trading — ISDA Schedule"**
Issues to mock:
- C-004 HIGH: No cross-default to other agreements
- C-002 HIGH: No adequate assurance of performance clause
- T-003 MEDIUM: Events of Default missing "merger event" and "credit event"
- T-005 MEDIUM: No setoff rights elected
- F-005 HIGH: FM clause appears to excuse payment obligations
- P-006 MEDIUM: Netting not elected
Missing: Cross-agreement netting, Mark-to-market margining, Sanctions provision

### 5. Backend — FastAPI API

**Contract Upload Endpoint:**
```python
@router.post("/api/contracts/upload")
async def upload_contract(
    file: UploadFile,
    contract_type: str = Form(...),
    party_perspective: str = Form(...),
    db: Session = Depends(get_db)
):
    # 1. Save file to local storage (./uploads/{uuid}/{filename})
    # 2. Create contract record in DB with status='uploaded'
    # 3. Extract text using parser service
    # 4. Update status to 'processing'
    # 5. Run analysis pipeline (synchronous for MVP)
    # 6. Save issues and missing clauses to DB
    # 7. Calculate and save risk score
    # 8. Update status to 'analyzed'
    # 9. Return contract_id + redirect URL
```

**Analysis Pipeline (backend/app/services/analyzer.py):**
```python
async def analyze_contract(contract_id: str, db: Session):
    contract = db.query(Contract).get(contract_id)
    text = contract.extracted_text

    # Step 1: Classify contract
    classification = await classify_contract(text[:3000])

    # Step 2: Chunk into sections
    chunks = chunk_by_sections(text)

    # Step 3: Extract and classify clauses from each chunk
    all_clauses = []
    for chunk in chunks:
        clauses = await extract_clauses(chunk, classification.contract_type)
        all_clauses.extend(clauses)

    # Step 4: Detect issues in each clause
    all_issues = []
    for clause in all_clauses:
        relevant_taxonomy = get_taxonomy_for_clause_type(clause.clause_type)
        issues = await detect_issues(
            clause, 
            relevant_taxonomy, 
            classification.contract_type,
            contract.party_perspective
        )
        all_issues.extend(issues)

    # Step 5: Detect missing clauses
    found_clause_types = {c.clause_type for c in all_clauses}
    missing = await detect_missing_clauses(
        found_clause_types, 
        classification.contract_type
    )

    # Step 6: Calculate risk score
    risk_score = calculate_risk_score(all_issues, missing)

    # Step 7: Save everything to DB
    save_analysis_results(db, contract_id, all_issues, missing, risk_score)
```

### 6. LLM Prompts

Store prompts in `backend/app/prompts/`. Each prompt module should export a function that builds the prompt string.

**Contract Classification Prompt (`classify.py`):**
```python
SYSTEM_PROMPT = """You are a senior energy attorney specializing in oil and gas commodity contracts.
Your task is to classify the type of contract and extract key metadata.
Always respond with valid JSON matching the specified schema."""

def build_classify_prompt(text_excerpt: str) -> str:
    return f"""Analyze the following contract excerpt and classify it.

CONTRACT TEXT (first 3000 characters):
{text_excerpt}

Return JSON with this exact schema:
{{
  "contract_type": "naesb | isda | lease | joa | crude_oil_psa | gas_gathering | other",
  "parties": [
    {{"name": "Party A name", "role": "buyer | seller | lessor | lessee | operator | non_operator | other"}},
    {{"name": "Party B name", "role": "..."}}
  ],
  "effective_date": "date string or null",
  "governing_law": "state/jurisdiction or null",
  "key_commodity": "natural_gas | crude_oil | refined_products | lng | other",
  "contract_title": "string"
}}"""
```

**Issue Detection Prompt (`detect_issues.py`):**
```python
SYSTEM_PROMPT = """You are a senior energy trading attorney with 20+ years of experience 
reviewing oil and gas commodity contracts. You identify risks, misalignments, and issues 
that could harm your client. Be specific, cite exact language, and provide actionable recommendations.
Always respond with valid JSON matching the specified schema."""

def build_issue_detection_prompt(
    clause_text: str,
    clause_type: str,
    contract_type: str,
    party_perspective: str,
    relevant_issues: list[dict]
) -> str:
    issues_description = "\n".join([
        f"- {i['code']}: {i['title']} ({i['severity']}) — {i['description']}"
        for i in relevant_issues
    ])
    
    return f"""Review this contract clause for potential issues.

CONTRACT TYPE: {contract_type}
YOUR CLIENT IS THE: {party_perspective}
CLAUSE TYPE: {clause_type}
CLAUSE TEXT:
\"\"\"
{clause_text}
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
```

**Missing Clauses Prompt (`missing_clauses.py`):**
```python
def build_missing_clauses_prompt(
    found_clause_types: list[str],
    contract_type: str,
    standard_clauses: list[dict]
) -> str:
    found = ", ".join(found_clause_types)
    standards = "\n".join([
        f"- {c['name']}: {c['description']}"
        for c in standard_clauses
    ])
    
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
```

### 7. Issue Taxonomy JSON

Create `backend/app/taxonomy/issues.json` containing the full issue taxonomy from the plan document (Section 4). Structure:
```json
{
  "categories": [
    {
      "id": "pricing",
      "name": "Pricing & Payment",
      "issues": [
        {
          "code": "P-001",
          "title": "Ambiguous royalty calculation basis",
          "severity": "HIGH",
          "description": "Royalty based on 'wellhead' vs 'point of sale'...",
          "applicable_contract_types": ["lease"],
          "applicable_clause_types": ["royalty", "pricing"]
        }
      ]
    }
  ]
}
```

Create `backend/app/taxonomy/standard_clauses.json` listing all expected clauses per contract type:
```json
{
  "naesb": [
    {"name": "Performance Obligation (Cover/Spot Price)", "clause_type": "performance_obligation", "required": true},
    {"name": "Force Majeure", "clause_type": "force_majeure", "required": true},
    {"name": "Credit Support / Adequate Assurance", "clause_type": "credit_support", "required": true},
    {"name": "Early Termination Damages", "clause_type": "termination", "required": true},
    {"name": "Netting", "clause_type": "pricing", "required": false},
    {"name": "Confidentiality", "clause_type": "confidentiality", "required": false},
    {"name": "Audit Rights", "clause_type": "audit_rights", "required": false},
    {"name": "Governing Law", "clause_type": "governing_law", "required": true},
    {"name": "Limitation of Liability", "clause_type": "limitation_of_liability", "required": false},
    {"name": "Indemnification", "clause_type": "indemnification", "required": false},
    {"name": "Sanctions/Embargo", "clause_type": "sanctions", "required": false}
  ],
  "isda": [...],
  "lease": [...],
  "joa": [...]
}
```

### 8. Section-Based Chunker

```python
# backend/app/services/chunker.py
import re

def chunk_by_sections(text: str, max_chunk_size: int = 4000) -> list[dict]:
    """Split contract text into sections based on headings."""
    
    # Match common contract section patterns
    patterns = [
        r'(?:^|\n)\s*(ARTICLE\s+[IVXLC\d]+[\.\:]?.*?)(?=\n)',
        r'(?:^|\n)\s*(Section\s+\d+[\.\d]*[\.\:]?.*?)(?=\n)',
        r'(?:^|\n)\s*(SECTION\s+\d+[\.\d]*[\.\:]?.*?)(?=\n)',
        r'(?:^|\n)\s*(\d+\.\d+[\.\d]*\s+[A-Z].*?)(?=\n)',
        r'(?:^|\n)\s*(§\s*\d+.*?)(?=\n)',
    ]
    
    combined_pattern = '|'.join(patterns)
    
    # Find all section starts
    matches = list(re.finditer(combined_pattern, text))
    
    if not matches:
        # No sections found — chunk by paragraph or fixed size
        return [{"text": text[i:i+max_chunk_size], "section": f"Chunk {i//max_chunk_size + 1}"} 
                for i in range(0, len(text), max_chunk_size)]
    
    chunks = []
    for i, match in enumerate(matches):
        start = match.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        section_text = text[start:end].strip()
        section_heading = match.group().strip()
        
        if len(section_text) > max_chunk_size:
            # Sub-chunk large sections
            for j in range(0, len(section_text), max_chunk_size):
                chunks.append({
                    "text": section_text[j:j+max_chunk_size],
                    "section": f"{section_heading} (part {j//max_chunk_size + 1})"
                })
        else:
            chunks.append({"text": section_text, "section": section_heading})
    
    return chunks
```

### 9. Risk Score Calculator

```python
# backend/app/services/risk_scorer.py

def calculate_risk_score(issues: list, missing_clauses: list) -> int:
    """Calculate 1-100 risk score. 100 = no issues, 1 = critical."""
    score = 100
    
    for issue in issues:
        if issue.severity == "HIGH":
            score -= 8
        elif issue.severity == "MEDIUM":
            score -= 4
        elif issue.severity == "LOW":
            score -= 2
    
    for clause in missing_clauses:
        if clause.severity == "HIGH":
            score -= 6
        elif clause.severity == "MEDIUM":
            score -= 3
        elif clause.severity == "LOW":
            score -= 1
    
    return max(1, min(100, score))
```

### 10. Environment Variables

```env
# Backend
DATABASE_URL=postgresql://user:pass@localhost:5432/clauseguard
OPENAI_API_KEY=sk-...
FILE_STORAGE_PATH=./uploads
CORS_ORIGINS=http://localhost:3000

# Frontend
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### 11. Key Implementation Notes

1. **Use OpenAI's structured output mode** (`response_format={"type": "json_object"}`) to ensure the LLM always returns valid JSON.

2. **Rate limiting**: Add a simple rate limit (5 analyses per hour per IP for unauthenticated users). For MVP, auth is optional — just use a simple API key or skip auth entirely.

3. **Error handling**: If LLM returns invalid JSON, retry once with a more explicit prompt. If still fails, return a partial analysis with a warning.

4. **File cleanup**: Delete uploaded files after 24 hours for unauthenticated users.

5. **CORS**: Configure FastAPI CORS to allow requests from the Next.js frontend.

6. **For MVP / Demo mode**: The demo page should work WITHOUT an OpenAI API key by using hardcoded mock data. This lets users try the app without any API costs.

7. **Contract text display**: When showing the extracted text, preserve line breaks and formatting as much as possible. Use a monospace font for the contract viewer.

8. **Mobile responsive**: The report page should stack to single column on mobile, with the contract viewer behind a "View Contract" tab/drawer.

---

## 12. Database Schema SQL

```sql
CREATE TABLE contracts (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    filename VARCHAR(255) NOT NULL,
    file_path TEXT NOT NULL,
    file_type VARCHAR(10) NOT NULL,
    contract_type VARCHAR(50) NOT NULL,
    party_perspective VARCHAR(50),
    extracted_text TEXT,
    classification_data JSONB,
    status VARCHAR(20) DEFAULT 'uploaded',
    risk_score INTEGER,
    created_at TIMESTAMP DEFAULT NOW(),
    analyzed_at TIMESTAMP
);

CREATE TABLE issues (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    contract_id UUID REFERENCES contracts(id) ON DELETE CASCADE,
    issue_code VARCHAR(20) NOT NULL,
    category VARCHAR(50) NOT NULL,
    severity VARCHAR(10) NOT NULL,
    title VARCHAR(255) NOT NULL,
    description TEXT NOT NULL,
    clause_text TEXT,
    clause_location VARCHAR(100),
    recommendation TEXT NOT NULL,
    standard_language TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE missing_clauses (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    contract_id UUID REFERENCES contracts(id) ON DELETE CASCADE,
    clause_name VARCHAR(255) NOT NULL,
    category VARCHAR(50) NOT NULL,
    severity VARCHAR(10) NOT NULL,
    why_needed TEXT NOT NULL,
    recommended_language TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);
```

---

## 13. Getting Started Commands

```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate
pip install fastapi uvicorn sqlalchemy alembic pymupdf python-docx openai pydantic python-multipart psycopg2-binary

# Run backend
uvicorn app.main:app --reload --port 8000

# Frontend
cd frontend
npx create-next-app@latest . --typescript --tailwind --eslint --app --src-dir=false
npx shadcn@latest init
npx shadcn@latest add button card badge tabs select dialog progress separator textarea
npm install zustand react-dropzone framer-motion axios

# Run frontend
npm run dev
```

---

## IMPORTANT REMINDERS FOR THE AI AGENT:

1. **Start with the demo mode working first** — hardcoded mock data, no LLM calls needed. This proves the UI works.
2. **Then add the real analysis pipeline** — connect OpenAI, implement the prompts, wire up file upload.
3. **The issue taxonomy JSON files are critical** — populate them fully from the plan document's Section 4.
4. **Dark theme is mandatory** — this is a finance/energy tool, not a consumer app.
5. **The report page is the hero page** — spend the most time making it beautiful and functional.
6. **Test with a real NAESB contract PDF** — download one from the Vector Pipeline link in the plan doc.
