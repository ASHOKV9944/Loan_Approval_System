from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from datetime import datetime
from enum import Enum

class DecisionStatus(str, Enum):
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    MANUAL_REVIEW = "MANUAL_REVIEW"
    PROCESSING = "PROCESSING"

class LoanApplicationRequest(BaseModel):
    applicant_id: str
    age: int = Field(..., ge=18, le=100)
    income: float = Field(..., gt=0)
    employment_type: str  # Employed, Self-Employed, Retired, etc.
    credit_score: int = Field(..., ge=300, le=850)
    loan_amount: float = Field(..., gt=0)
    tenure_months: int = Field(..., gt=0)
    existing_liabilities: float = Field(default=0, ge=0)
    location: str
    application_timestamp: Optional[datetime] = None

class ApplicantProfile(BaseModel):
    applicant_id: str
    income_stability_score: float
    employment_risk: str  # Low, Medium, High
    credit_history_summary: str
    application_completeness: float
    flags: Optional[Dict[str, Any]] = None

class FinancialRiskAnalysis(BaseModel):
    debt_to_income_ratio: float
    credit_score_risk_level: str  # Low, Medium, High
    loan_amount_risk: str
    anomaly_detection: Optional[str] = None
    risk_score: float
    reasoning: str

class LoanDecision(BaseModel):
    classification: DecisionStatus
    risk_score: float
    confidence_level: float
    key_decision_factors: list[str]
    explanation: str
    recommended_action: Optional[str] = None

class ComplianceAction(BaseModel):
    action_taken: str
    notification_sent: bool
    case_id: str
    timestamp: datetime
    summary: str

class LoanApplicationResponse(BaseModel):
    application_id: str
    status: DecisionStatus
    decision: LoanDecision
    applicant_profile: ApplicantProfile
    financial_analysis: FinancialRiskAnalysis
    compliance_action: ComplianceAction
    processing_time_ms: float
    created_at: datetime
