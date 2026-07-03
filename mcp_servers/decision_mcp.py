"""
MCP Server: DecisionSynthesis
Handles loan decision synthesis and determination
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from enum import Enum
import uvicorn
import os

app = FastAPI(title="DecisionSynthesis MCP Server")

class DecisionStatus(str, Enum):
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    MANUAL_REVIEW = "MANUAL_REVIEW"

class LoanDecisionRequest(BaseModel):
    applicant_id: str
    credit_score: int
    income_stability_score: float
    employment_risk: str
    debt_to_income_ratio: float
    credit_score_risk_level: str
    loan_amount_risk: str
    risk_score: float
    anomaly_detection: Optional[str] = None

class LoanDecisionResponse(BaseModel):
    applicant_id: str
    classification: DecisionStatus
    risk_score: float
    confidence_level: float
    key_decision_factors: List[str]
    explanation: str
    recommended_action: Optional[str] = None

def synthesize_decision(request: LoanDecisionRequest) -> tuple[DecisionStatus, float, List[str]]:
    """Synthesize loan decision based on multiple factors"""
    factors = []
    approval_score = 0.0

    # Credit score factor
    if request.credit_score >= 750:
        approval_score += 0.25
        factors.append("Excellent credit score")
    elif request.credit_score >= 650:
        approval_score += 0.15
        factors.append("Good credit score")
    elif request.credit_score >= 550:
        approval_score += 0.05
        factors.append("Fair credit score - requires review")
    else:
        factors.append("Poor credit score - significant concern")

    # Income stability factor
    if request.income_stability_score >= 0.75:
        approval_score += 0.25
        factors.append("Strong income stability")
    elif request.income_stability_score >= 0.6:
        approval_score += 0.15
        factors.append("Adequate income stability")
    else:
        factors.append("Income stability concerns")

    # Employment risk factor
    if request.employment_risk == "Low":
        approval_score += 0.2
        factors.append("Low employment risk")
    elif request.employment_risk == "Medium":
        approval_score += 0.1
        factors.append("Moderate employment risk")
    else:
        factors.append("High employment risk")

    # DTI factor
    if request.debt_to_income_ratio <= 0.35:
        approval_score += 0.15
        factors.append("Healthy debt-to-income ratio")
    elif request.debt_to_income_ratio <= 0.43:
        approval_score += 0.08
        factors.append("Acceptable debt-to-income ratio")
    elif request.debt_to_income_ratio <= 0.50:
        approval_score += 0.02
        factors.append("High debt-to-income ratio - review needed")
    else:
        factors.append("Excessive debt burden")

    # Risk score factor
    if request.risk_score <= 0.3:
        approval_score += 0.15
        factors.append("Low overall financial risk")
    elif request.risk_score <= 0.5:
        approval_score += 0.08
        factors.append("Moderate financial risk")
    else:
        factors.append("High financial risk detected")

    # Anomaly detection
    if request.anomaly_detection:
        factors.append(f"Anomaly flagged: {request.anomaly_detection}")
        approval_score -= 0.1

    # Determine decision
    if approval_score >= 0.7:
        decision = DecisionStatus.APPROVED
    elif approval_score >= 0.4:
        decision = DecisionStatus.MANUAL_REVIEW
    else:
        decision = DecisionStatus.REJECTED

    return decision, min(approval_score, 1.0), factors

@app.post("/synthesize-decision", response_model=LoanDecisionResponse)
def synthesize_decision_endpoint(request: LoanDecisionRequest) -> LoanDecisionResponse:
    """Synthesize and return loan decision"""
    try:
        decision, confidence, factors = synthesize_decision(request)

        explanation = f"Decision: {decision.value}. "
        explanation += f"Overall confidence: {confidence:.0%}. "
        explanation += f"Key factors: {', '.join(factors[:3])}"

        recommended_action = None
        if decision == DecisionStatus.APPROVED:
            recommended_action = "Process approval and generate offer letter"
        elif decision == DecisionStatus.REJECTED:
            recommended_action = "Send rejection notice with reason codes"
        else:
            recommended_action = "Route to loan officer for manual review"

        return LoanDecisionResponse(
            applicant_id=request.applicant_id,
            classification=decision,
            risk_score=request.risk_score,
            confidence_level=confidence,
            key_decision_factors=factors,
            explanation=explanation,
            recommended_action=recommended_action,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "DecisionSynthesis MCP"}

if __name__ == "__main__":
    port = int(os.getenv("MCP_DECISION_PORT", 8003))
    uvicorn.run(app, host="0.0.0.0", port=port)
