"""Loan approval agents module"""
from agents.applicant_agent import ApplicantProfileAgent
from agents.risk_agent import FinancialRiskAgent
from agents.decision_agent import LoanDecisionAgent
from agents.compliance_agent import ComplianceAgent

__all__ = [
    "ApplicantProfileAgent",
    "FinancialRiskAgent",
    "LoanDecisionAgent",
    "ComplianceAgent",
]
