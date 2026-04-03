from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ContractUploadResponse(BaseModel):
    contract_id: str
    redirect_url: str
    status: str


class ContractSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    filename: str
    contract_type: str
    party_perspective: str | None
    status: str
    risk_score: int | None
    created_at: datetime
    analyzed_at: datetime | None


class ClassificationData(BaseModel):
    contract_type: str | None = None
    parties: list[dict] | None = None
    effective_date: str | None = None
    governing_law: str | None = None
    key_commodity: str | None = None
    contract_title: str | None = None


class ContractDetail(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    filename: str
    file_type: str
    contract_type: str
    party_perspective: str | None
    extracted_text: str | None
    classification_data: dict | None
    status: str
    risk_score: int | None
    created_at: datetime
    analyzed_at: datetime | None


class ReportIssue(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    issue_code: str
    category: str
    severity: str
    title: str
    description: str
    clause_text: str | None
    clause_location: str | None
    recommendation: str
    standard_language: str | None


class ReportMissingClause(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    clause_name: str
    category: str
    severity: str
    why_needed: str
    recommended_language: str | None


class AnalysisReport(BaseModel):
    contract: ContractDetail
    issues: list[ReportIssue]
    missing_clauses: list[ReportMissingClause]
    counts: dict[str, int] = Field(default_factory=dict)
