# ClauseGuard: AI-Powered Oil & Gas Commodity Contract Analyzer

## Full Project Specification & Implementation Plan

---

## 1. Product Concept

**ClauseGuard** is a full-stack web application that allows energy traders, in-house counsel, landowners, and compliance teams to upload oil and gas commodity contracts (PDFs, DOCX, or plain text) and receive an AI-powered analysis that identifies risks, misalignments, missing clauses, and deviations from industry-standard terms.

### Target Users
- **Energy trading desks** reviewing NAESB/ISDA counterparty agreements
- **In-house legal teams** at E&P (exploration & production) companies
- **Landowners and mineral rights holders** reviewing lease agreements
- **M&A due diligence teams** scanning contract portfolios during acquisitions
- **Compliance officers** auditing contract portfolios for regulatory gaps

### Core Value Proposition
Oil and gas contracts are among the most dispute-intensive in the world economy. Common issues include ambiguous royalty provisions, vague termination clauses, hidden cost deductions, inadequate force majeure language, and misaligned credit support terms. Manual review is slow (hours per contract) and error-prone. ClauseGuard reduces review time to minutes and catches issues humans commonly miss.

---

## 2. The Problem: Why This Tool Is Needed

### Industry Pain Points (Based on Research)

1. **Ambiguous Royalty Provisions**: Contracts often base royalties on "wellhead" value vs. "point of sale" value — a distinction that can reduce landowner/investor earnings by 15-30% through post-production cost deductions (transportation, processing, marketing fees).

2. **Vague Termination & "Held by Production" (HBP) Clauses**: Poorly defined HBP clauses allow operators to maintain lease control indefinitely with minimal production, preventing landowners from negotiating better terms.

3. **Hidden Post-Production Cost Deductions**: Operators can pass unfair shares of transportation, processing, and marketing costs onto investors/landowners through buried contract language.

4. **Inadequate Force Majeure Provisions**: After COVID-19 and recent geopolitical disruptions (Russia/Ukraine sanctions), FM clauses in commodity contracts have become critical. Many legacy contracts have narrow FM definitions that don't cover modern disruptions (cyber attacks, pandemics, sanctions).

5. **Credit Support & Collateral Gaps**: Post-Lehman Brothers, energy trading contracts need robust credit support terms. Weak collateral provisions expose counterparties to massive losses in default scenarios.

6. **Regulatory Compliance Gaps**: Failure to include proper Dodd-Frank compliance language, CFTC reporting requirements, or environmental compliance obligations can result in penalties.

7. **Misaligned Cross-Agreement Netting**: When parties trade under multiple agreements (ISDA + NAESB + EEI), misaligned cross-default and cross-netting provisions can lead to unexpected exposure.

8. **JOA (Joint Operating Agreement) Issues**: Disputes over work program & budget approvals, sole risk operations, default remedies, and operator cost overruns are extremely common in upstream JOAs.

9. **Missing Standard Clauses**: Contracts that omit industry-standard protections (adequate assurance of performance, audit rights, limitation of liability, dispute resolution) expose parties to unnecessary risk.

10. **Inconsistent Defined Terms**: Definitions like "Contract Quantity," "Delivery Point," "Spot Price," and "Business Day" that are vaguely defined or inconsistent between sections create interpretation disputes.

---

## 3. Specific Contract Types to Support

The app should focus on these primary contract types used in North American oil & gas commodity trading:

### Primary (Must-Have)
1. **NAESB Base Contract for Sale and Purchase of Natural Gas** — The industry standard for physical gas trading. Includes Base Contract, General Terms & Conditions, Transaction Confirmations, and Special Provisions.
2. **ISDA Master Agreement (with Energy Annexes)** — Governs financial energy derivatives (swaps, options). Includes the Schedule, Credit Support Annex (CSA), and North American Gas/Oil Annexes.
3. **Oil & Gas Lease Agreements** — Between landowners/mineral rights holders and operators. Covers royalty rates, HBP clauses, surface use, and environmental obligations.

### Secondary (Nice-to-Have)
4. **Joint Operating Agreements (JOA)** — Multi-party agreements governing joint exploration and production.
5. **Gas Gathering & Processing Agreements** — Midstream contracts for gathering, processing, and transporting gas.
6. **Crude Oil Purchase & Sale Agreements** — Physical crude contracts with delivery, pricing, and quality specs.

---

## 4. What the AI Should Scan For (Issue Taxonomy)

### Category 1: Pricing & Payment Issues
| Issue ID | Issue | Severity | Description |
|----------|-------|----------|-------------|
| P-001 | Ambiguous royalty calculation basis | HIGH | Royalty based on "wellhead" vs. "point of sale" — flag if wellhead-based |
| P-002 | Undefined or vague pricing index | HIGH | Contract Price references a publication/index that is not clearly specified |
| P-003 | Missing price adjustment mechanism | MEDIUM | No mechanism for price reopener or market-based adjustment for long-term contracts |
| P-004 | Unclear cost deduction provisions | HIGH | Post-production costs (transport, processing, marketing) deductible without caps |
| P-005 | Payment timing misalignment | MEDIUM | Payment due dates that don't align with industry standard (25th of month following delivery) |
| P-006 | Missing netting provisions | MEDIUM | No netting of mutual obligations, increasing settlement risk |

### Category 2: Performance & Delivery Issues
| Issue ID | Issue | Severity | Description |
|----------|-------|----------|-------------|
| D-001 | Vague delivery point definition | HIGH | "Delivery Point(s)" not precisely defined with pipeline/meter specifics |
| D-002 | Missing quantity tolerance | MEDIUM | No tolerance band for delivery quantity variations |
| D-003 | Unclear Firm vs. Interruptible designation | HIGH | Contract doesn't clearly specify if obligations are Firm or Interruptible |
| D-004 | Inadequate performance standard | MEDIUM | Neither "Cover Standard" nor "Spot Price Standard" clearly elected for breach remedies |
| D-005 | Missing quality specifications | MEDIUM | Gas quality (BTU content, H2S limits) or crude quality (API gravity, sulfur) not specified |

### Category 3: Credit & Collateral Issues
| Issue ID | Issue | Severity | Description |
|----------|-------|----------|-------------|
| C-001 | No credit support / collateral provisions | HIGH | No CSA or collateral mechanism despite material exposure |
| C-002 | Inadequate assurance of performance | HIGH | No right to demand adequate assurance when counterparty creditworthiness declines |
| C-003 | Missing mark-to-market margining | MEDIUM | No mechanism for periodic margin calls on net exposure |
| C-004 | Weak cross-default provisions | HIGH | Events of default don't include cross-default to other agreements |
| C-005 | No threshold for credit support | MEDIUM | Independent Amount or Threshold not specified in CSA |

### Category 4: Termination & Default Issues
| Issue ID | Issue | Severity | Description |
|----------|-------|----------|-------------|
| T-001 | Overly broad HBP clause | HIGH | "Held by Production" clause with no minimum production threshold |
| T-002 | Missing early termination damages | HIGH | Early Termination Damages not elected (NAESB Section 10.3) |
| T-003 | Vague Events of Default | MEDIUM | Default triggers not comprehensive (should include: non-payment, non-delivery, misrepresentation, merger events, bankruptcy) |
| T-004 | No cure period for defaults | MEDIUM | No grace period before termination rights trigger |
| T-005 | Missing setoff rights | MEDIUM | No right to setoff amounts owed against amounts due |
| T-006 | Unclear termination mechanics | MEDIUM | No defined process for termination notice, calculation of damages, and final settlement |

### Category 5: Force Majeure & Risk Allocation
| Issue ID | Issue | Severity | Description |
|----------|-------|----------|-------------|
| F-001 | Narrow FM definition | HIGH | FM events list doesn't include modern risks (cyber, pandemic, sanctions) |
| F-002 | Missing "reasonable endeavours" obligation | MEDIUM | No requirement for FM-claiming party to mitigate |
| F-003 | No FM notice requirement | MEDIUM | No obligation to notify counterparty of FM event within specified timeframe |
| F-004 | Missing FM termination right | MEDIUM | No right to terminate if FM persists beyond a threshold period |
| F-005 | FM excuses payment obligations | HIGH | FM clause improperly excuses payment obligations (should only excuse delivery/receipt) |
| F-006 | No sanctions/embargo clause | MEDIUM | Missing separate sanctions compliance provision |

### Category 6: Legal & Regulatory Issues
| Issue ID | Issue | Severity | Description |
|----------|-------|----------|-------------|
| L-001 | Missing governing law | HIGH | No choice of law provision |
| L-002 | Unfavorable dispute resolution | MEDIUM | Mandatory arbitration in unfavorable jurisdiction |
| L-003 | Missing regulatory compliance warranty | MEDIUM | No warranty of compliance with applicable regulations (CFTC, FERC, environmental) |
| L-004 | No confidentiality provisions | LOW | Confidentiality not elected or not addressed |
| L-005 | Missing audit rights | MEDIUM | No right to audit counterparty's books, records, and measurements |
| L-006 | Weak indemnification | MEDIUM | One-sided or missing indemnification provisions |
| L-007 | No limitation of liability | MEDIUM | Missing cap on liability or exclusion of consequential damages |
| L-008 | Missing insurance requirements | MEDIUM | No requirement for operator to maintain insurance coverage |

### Category 7: Structural & Drafting Issues
| Issue ID | Issue | Severity | Description |
|----------|-------|----------|-------------|
| S-001 | Undefined terms used in contract | HIGH | Terms used in the body that are not defined in the definitions section |
| S-002 | Inconsistent defined terms | HIGH | Same term defined differently in different sections |
| S-003 | Missing standard sections | MEDIUM | Key sections from NAESB/ISDA template omitted without replacement |
| S-004 | Conflicting provisions | HIGH | Two clauses that contradict each other |
| S-005 | Missing entire agreement / merger clause | LOW | No provision stating the contract constitutes the entire agreement |
| S-006 | Unclear amendment procedures | MEDIUM | No specification of how the contract can be amended (should require written consent) |

---

## 5. Datasets & Data Sources

### Open Source / Free Datasets for Training & Demo Contracts

1. **CUAD (Contract Understanding Atticus Dataset)**
   - 510 commercial contracts with 41 clause types annotated
   - Sourced from SEC EDGAR Exhibit 10 filings
   - Available on GitHub and HuggingFace under CC BY 4.0
   - URL: https://www.atticusprojectai.org/cuad
   - Best for: Training clause identification models and building the baseline analysis

2. **ACORD (Atticus Clause Retrieval Dataset)**
   - 114 expert queries, 126,000+ query-clause pairs rated 1-5 stars
   - Covers: Limitation of Liability, Indemnification, Change of Control, Most Favored Nation, etc.
   - Available on HuggingFace: `theatticusproject/acord`
   - Best for: Building the clause comparison/benchmark engine

3. **ContractNLI**
   - 607 annotated contracts (NDAs) with 17 hypotheses
   - Document-level natural language inference
   - From Stanford NLP, CC BY 4.0
   - URL: https://stanfordnlp.github.io/contract-nli/
   - Best for: Training the "is this clause present/absent/contradictory" detection

4. **SEC EDGAR Full-Text Search (Free)**
   - Use EDGAR's full-text search (https://efts.sec.gov/LATEST/search-index?q=%22natural+gas%22+%22base+contract%22&dateRange=custom&startdt=2020-01-01&enddt=2026-04-01&forms=10-K,10-Q,8-K) to find oil & gas contracts
   - Filter by SIC codes for oil & gas companies (1311, 1381, 1382, 4922, 4924, 5171)
   - Download Exhibit 10 attachments containing actual material contracts
   - This is the best FREE source of real oil & gas contracts

5. **NAESB Base Contract Template (Public)**
   - Multiple versions available as PDFs from public utility company websites
   - Example: Vector Pipeline NAESB form (https://www.vector-pipeline.com/~/media/EepEeqMep/Site-Documents/Vector/NAESB-Base-Contract-for-Sale-and-Purchase-of-Natural-Gas.pdf)
   - Use as the "gold standard" template to compare uploaded contracts against

6. **SEC-API Exhibit 10 Dataset (Paid, but excellent)**
   - 1,760,000+ Exhibit 10 contract documents from 1994-present
   - 34.3 GB total, updated daily
   - URL: https://sec-api.io/datasets/exhibit-10-content
   - Best for: Building a large corpus of real contracts for analysis

### Recommended Approach for Demo/MVP
- Download 50-100 oil & gas contracts from SEC EDGAR using full-text search (free)
- Use CUAD annotations as the foundation for clause identification
- Use the NAESB Base Contract template as the "standard" to compare against
- Store these as demo contracts users can analyze without uploading their own

---

## 6. Tech Stack

### Frontend
- **Next.js 15** (React, App Router, Server Components)
- **TypeScript**
- **Tailwind CSS** for styling
- **shadcn/ui** for component library
- **react-pdf** or **PDF.js** for in-browser PDF preview
- **Zustand** for client state management

### Backend
- **FastAPI** (Python 3.12+) — async, perfect for AI/ML workloads
- **Pydantic v2** for request/response validation
- **SQLAlchemy** + **Alembic** for ORM and migrations
- **Celery** + **Redis** for async job processing (contract analysis takes time)
- **PostgreSQL** for persistent storage

### AI/ML Pipeline
- **PyMuPDF (fitz)** for PDF text extraction (fastest, best layout preservation)
- **python-docx** for DOCX parsing
- **OpenAI GPT-4o or Anthropic Claude Sonnet** via API for contract analysis
- **LangChain** for prompt orchestration, chunking, and structured output
- **Pydantic** structured output for enforcing JSON schema on LLM responses

### Infrastructure
- **Docker** + **Docker Compose** for local development
- **Vercel** for frontend deployment
- **Railway** or **Render** for backend deployment
- **Supabase** or **Neon** for managed PostgreSQL
- **Redis Cloud** or **Upstash** for Redis
- **AWS S3** or **Cloudflare R2** for file storage

### Key Architecture Decisions
1. **No fine-tuning needed** — Use prompt engineering with GPT-4o/Claude for analysis. The issue taxonomy above IS the prompt context.
2. **Chunking strategy** — Section-based chunking (split by numbered sections, articles, and headings) rather than naive token-based chunking. Oil & gas contracts follow predictable structures.
3. **Two-pass analysis** — Pass 1: Extract and classify all clauses. Pass 2: Analyze each clause against the issue taxonomy.
4. **Structured output** — Force LLM to return JSON matching a Pydantic schema for each issue found.

---

## 7. Application Architecture

```
┌─────────────────────────────────────────────────┐
│                   FRONTEND                       │
│              Next.js 15 + TypeScript             │
│                                                  │
│  ┌──────────┐ ┌──────────┐ ┌──────────────────┐ │
│  │ Upload   │ │Dashboard │ │ Analysis Report  │ │
│  │ Page     │ │ (History)│ │ (Interactive)    │ │
│  └──────────┘ └──────────┘ └──────────────────┘ │
└─────────────────────┬───────────────────────────┘
                      │ REST API
┌─────────────────────▼───────────────────────────┐
│                   BACKEND                        │
│              FastAPI (Python)                     │
│                                                  │
│  ┌──────────┐ ┌──────────┐ ┌──────────────────┐ │
│  │ Upload   │ │ Analysis │ │ Report           │ │
│  │ Service  │ │ Engine   │ │ Generator        │ │
│  └──────────┘ └──────────┘ └──────────────────┘ │
│                      │                           │
│  ┌──────────┐ ┌──────────┐ ┌──────────────────┐ │
│  │ PDF      │ │ LLM      │ │ Issue            │ │
│  │ Parser   │ │ Client   │ │ Taxonomy DB      │ │
│  └──────────┘ └──────────┘ └──────────────────┘ │
└──────┬──────────────┬───────────────┬───────────┘
       │              │               │
  ┌────▼────┐  ┌──────▼──────┐ ┌─────▼─────┐
  │ S3/R2   │  │ OpenAI /    │ │PostgreSQL │
  │ Storage │  │ Anthropic   │ │ + Redis   │
  └─────────┘  └─────────────┘ └───────────┘
```

### Page Structure

1. **Landing Page** (`/`)
   - Hero section explaining what ClauseGuard does
   - "Upload Contract" CTA button
   - Feature highlights (what issues it detects)
   - Demo mode button (analyze a sample contract)

2. **Upload Page** (`/upload`)
   - Drag-and-drop file upload (PDF, DOCX, TXT)
   - Contract type selector (NAESB, ISDA, Oil & Gas Lease, JOA, Other)
   - "Which party are you?" selector (Buyer/Seller, Lessor/Lessee, Operator/Non-Operator)
   - Optional: Paste contract text directly
   - Progress indicator during analysis

3. **Analysis Report Page** (`/report/[id]`)
   - **Summary Dashboard**: Overall risk score (1-100), issue counts by severity (HIGH/MEDIUM/LOW)
   - **Issue Cards**: Each issue found displayed as a card with:
     - Issue ID and name
     - Severity badge (HIGH = red, MEDIUM = yellow, LOW = blue)
     - Category tag
     - The problematic clause text (highlighted)
     - AI explanation of the issue
     - Recommended fix / standard language
   - **Contract Viewer**: Side-by-side PDF view with highlighted problem areas
   - **Missing Clauses Section**: Clauses that SHOULD be present but are missing
   - **Export Options**: Download report as PDF, share link

4. **Dashboard** (`/dashboard`)
   - History of analyzed contracts
   - Aggregate risk metrics
   - Trending issues across contracts

5. **Demo Page** (`/demo`)
   - Pre-loaded sample NAESB contract with analysis results
   - Interactive walkthrough of features

---

## 8. Database Schema

```sql
-- Users table
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(255),
    company VARCHAR(255),
    role VARCHAR(50), -- 'trader', 'legal', 'landowner', 'compliance'
    created_at TIMESTAMP DEFAULT NOW()
);

-- Uploaded contracts
CREATE TABLE contracts (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id),
    filename VARCHAR(255) NOT NULL,
    file_url TEXT NOT NULL, -- S3/R2 URL
    file_type VARCHAR(10) NOT NULL, -- 'pdf', 'docx', 'txt'
    contract_type VARCHAR(50) NOT NULL, -- 'naesb', 'isda', 'lease', 'joa', 'other'
    party_perspective VARCHAR(50), -- 'buyer', 'seller', 'lessor', 'lessee', etc.
    extracted_text TEXT,
    status VARCHAR(20) DEFAULT 'uploaded', -- 'uploaded', 'processing', 'analyzed', 'failed'
    risk_score INTEGER, -- 1-100
    created_at TIMESTAMP DEFAULT NOW(),
    analyzed_at TIMESTAMP
);

-- Individual issues found
CREATE TABLE issues (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    contract_id UUID REFERENCES contracts(id) ON DELETE CASCADE,
    issue_code VARCHAR(10) NOT NULL, -- 'P-001', 'D-002', etc.
    category VARCHAR(50) NOT NULL, -- 'pricing', 'delivery', 'credit', etc.
    severity VARCHAR(10) NOT NULL, -- 'HIGH', 'MEDIUM', 'LOW'
    title VARCHAR(255) NOT NULL,
    description TEXT NOT NULL,
    clause_text TEXT, -- The actual text from the contract
    clause_location VARCHAR(100), -- 'Section 3.2', 'Article V', etc.
    recommendation TEXT NOT NULL,
    standard_language TEXT, -- What the clause should say
    created_at TIMESTAMP DEFAULT NOW()
);

-- Missing clauses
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

-- Analysis jobs (for async processing)
CREATE TABLE analysis_jobs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    contract_id UUID REFERENCES contracts(id) ON DELETE CASCADE,
    status VARCHAR(20) DEFAULT 'queued', -- 'queued', 'processing', 'completed', 'failed'
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    error_message TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);
```

---

## 9. AI Analysis Pipeline (Detailed)

### Step 1: Document Ingestion
```python
# Parse uploaded file
if file_type == "pdf":
    text = extract_text_with_pymupdf(file)  # PyMuPDF for speed + quality
elif file_type == "docx":
    text = extract_text_with_python_docx(file)
else:
    text = file.read()
```

### Step 2: Contract Classification
Send the first ~2000 tokens to the LLM to classify the contract type and extract metadata:
```
Prompt: "Classify this contract. Return JSON with:
- contract_type: 'naesb' | 'isda' | 'lease' | 'joa' | 'crude_oil_psa' | 'gas_gathering' | 'other'
- parties: [{name, role}]
- effective_date: string
- governing_law: string
- key_commodity: 'natural_gas' | 'crude_oil' | 'refined_products' | 'lng' | 'other'
"
```

### Step 3: Section-Based Chunking
Split the contract into logical sections based on headings:
```python
import re
# Match patterns like "Section 1.", "ARTICLE I", "1.1", "§3"
section_pattern = r'(?:Section|SECTION|Article|ARTICLE|§)\s*\d+[\.\d]*|^\d+\.\d+'
chunks = split_by_sections(text, section_pattern)
```

### Step 4: Two-Pass Analysis

**Pass 1 — Clause Extraction & Classification:**
For each chunk, identify what clause type it represents:
```
Prompt: "You are analyzing an oil & gas commodity contract. For this section,
identify which clause categories are present from this list:
[royalty, pricing, delivery, quantity, performance_obligation, credit_support,
termination, default, force_majeure, indemnification, limitation_of_liability,
governing_law, dispute_resolution, confidentiality, audit_rights, insurance,
representations, defined_terms, amendments, entire_agreement, notices]

Return JSON array of: {clause_type, text_excerpt, section_reference}"
```

**Pass 2 — Issue Detection:**
For each classified clause, run it against the issue taxonomy:
```
Prompt: "You are a senior energy trading attorney reviewing an oil & gas contract clause.

CLAUSE TYPE: {clause_type}
CLAUSE TEXT: {clause_text}
CONTRACT TYPE: {contract_type}
PARTY PERSPECTIVE: {party_perspective}

Check for these specific issues:
{relevant_issues_from_taxonomy}

For each issue found, return JSON:
{
  "issue_code": "P-001",
  "severity": "HIGH",
  "title": "Ambiguous royalty calculation basis",
  "description": "The royalty provision bases calculation on wellhead value rather than point of sale...",
  "clause_text": "exact quote from the contract",
  "clause_location": "Section 3.2",
  "recommendation": "Amend to specify royalty calculation at the point of sale...",
  "standard_language": "Royalty payments shall be calculated based on the gross proceeds received by Lessee at the point of sale..."
}

If no issues found for this clause, return an empty array.
Be specific and cite exact language from the clause."
```

### Step 5: Missing Clause Detection
After all sections are analyzed, check what's missing:
```
Prompt: "Based on the complete analysis of this {contract_type} contract,
the following clause types were identified: {found_clauses}.

For a standard {contract_type} contract, the following clauses are
typically required: {standard_clause_list}.

Identify which standard clauses are MISSING and explain why each is important.
Return JSON array of: {clause_name, category, severity, why_needed, recommended_language}"
```

### Step 6: Risk Score Calculation
```python
def calculate_risk_score(issues, missing_clauses):
    score = 100  # Start at 100 (perfect)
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
    return max(1, min(100, score))
```

---

## 10. API Endpoints

```
POST   /api/auth/register        — Create account
POST   /api/auth/login            — Login
POST   /api/contracts/upload      — Upload a contract file
GET    /api/contracts              — List user's contracts
GET    /api/contracts/{id}        — Get contract details
GET    /api/contracts/{id}/report — Get full analysis report
GET    /api/contracts/{id}/issues — Get all issues for a contract
POST   /api/contracts/{id}/reanalyze — Re-run analysis
GET    /api/contracts/{id}/export/pdf — Export report as PDF
DELETE /api/contracts/{id}        — Delete a contract

GET    /api/demo/contracts        — List demo contracts
GET    /api/demo/contracts/{id}/report — Get demo analysis report

GET    /api/taxonomy/issues       — Get full issue taxonomy
GET    /api/taxonomy/clauses      — Get standard clause library
```

---

## 11. Key UI/UX Requirements

### Upload Experience
- Large drag-and-drop zone with animated border
- Show file type icons (PDF, DOCX, TXT)
- Inline validation (max file size: 50MB, accepted formats)
- Progress bar during upload + analysis
- Real-time status updates via polling or SSE

### Analysis Report
- Top: Large risk score circle with color coding (green 70-100, yellow 40-69, red 1-39)
- Issue count badges: "5 HIGH | 3 MEDIUM | 2 LOW"
- Filterable/sortable issue list
- Each issue card expandable to show full details
- Click on issue → scroll to highlighted text in contract viewer
- "Missing Clauses" section with recommended language user can copy

### Visual Design
- Dark-mode-first design (energy/finance aesthetic)
- Color palette: Deep navy (#0f172a) background, emerald (#10b981) for safe, amber (#f59e0b) for warnings, red (#ef4444) for high severity
- Clean typography: Inter for body, JetBrains Mono for contract text
- Subtle animations for loading states and transitions

---

## 12. Sample Demo Data

Include 3 pre-loaded demo contracts:

1. **"NAESB Base Contract — Wellspring Energy Partners"**: A natural gas base contract with intentionally inserted issues (wellhead royalty basis, missing FM clause, no credit support, vague delivery point)

2. **"Oil & Gas Lease — Permian Basin"**: A lease agreement with an overly broad HBP clause, hidden cost deductions, weak indemnification, and no environmental compliance warranty

3. **"ISDA Schedule — CrossBorder Trading LLC"**: An ISDA schedule with missing cross-default provisions, no adequate assurance clause, narrow Events of Default, and no setoff rights

---
