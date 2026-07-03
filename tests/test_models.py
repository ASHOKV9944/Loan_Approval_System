"""
Unit tests for data models and validation
"""
import pytest
from src.models import (
    LoanApplicationRequest,
    DecisionStatus,
    FinancialRiskAnalysis,
)

def test_loan_application_request_valid():
    """Test creating a valid loan application request"""
    app = LoanApplicationRequest(
        applicant_id="APP001",
        age=35,
        income=60000,
        employment_type="Employed",
        credit_score=700,
        loan_amount=100000,
        tenure_months=60,
        existing_liabilities=5000,
        location="San Francisco",
    )
    assert app.applicant_id == "APP001"
    assert app.credit_score == 700

def test_loan_application_invalid_age():
    """Test that invalid age is rejected"""
    with pytest.raises(ValueError):
        LoanApplicationRequest(
            applicant_id="APP001",
            age=15,  # Below minimum of 18
            income=60000,
            employment_type="Employed",
            credit_score=700,
            loan_amount=100000,
            tenure_months=60,
            location="San Francisco",
        )

def test_loan_application_invalid_credit_score():
    """Test that invalid credit score is rejected"""
    with pytest.raises(ValueError):
        LoanApplicationRequest(
            applicant_id="APP001",
            age=35,
            income=60000,
            employment_type="Employed",
            credit_score=900,  # Above maximum of 850
            loan_amount=100000,
            tenure_months=60,
            location="San Francisco",
        )

def test_decision_status_enum():
    """Test DecisionStatus enum values"""
    assert DecisionStatus.APPROVED.value == "APPROVED"
    assert DecisionStatus.REJECTED.value == "REJECTED"
    assert DecisionStatus.MANUAL_REVIEW.value == "MANUAL_REVIEW"

def test_financial_risk_analysis():
    """Test creating financial risk analysis"""
    risk = FinancialRiskAnalysis(
        debt_to_income_ratio=0.35,
        credit_score_risk_level="Low",
        loan_amount_risk="Medium",
        risk_score=0.25,
        reasoning="DTI is healthy and credit score is good",
    )
    assert risk.debt_to_income_ratio == 0.35
    assert risk.risk_score == 0.25

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
