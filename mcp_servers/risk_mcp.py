"""
MCP Server: RiskRulesDB
Handles financial risk analysis and anomaly detection
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import uvicorn
import os

app = FastAPI(title="RiskRulesDB MCP Server")

class RiskAnalysisRequest(BaseModel):
    applicant_id: str
    income: float
    existing_liabilities: float
    loan_amount: float
    tenure_months: int
    credit_score: int

class RiskAnalysisResponse(BaseModel):
    applicant_id: str
    debt_to_income_ratio: float
    credit_score_risk_level: str
    loan_amount_risk: str
    anomaly_detection: Optional[str] = None
    risk_score: float
    reasoning: str

def calculate_dti_ratio(monthly_income: float, total_liabilities: float, new_loan_payment: float) -> float:
    """Calculate debt-to-income ratio"""
    total_monthly_debt = total_liabilities + new_loan_payment
    if monthly_income == 0:
        return 1.0
    dti = total_monthly_debt / monthly_income
    return round(min(dti, 1.0), 3)

def calculate_monthly_payment(loan_amount: float, tenure_months: int, annual_rate: float = 0.08) -> float:
    """Calculate monthly loan payment using EMI formula"""
    monthly_rate = annual_rate / 12
    if monthly_rate == 0:
        return loan_amount / tenure_months
    payment = (loan_amount * monthly_rate * (1 + monthly_rate) ** tenure_months) / (
        (1 + monthly_rate) ** tenure_months - 1
    )
    return payment

def assess_credit_risk(credit_score: int) -> tuple[str, float]:
    """Assess credit risk based on credit score"""
    if credit_score >= 750:
        return "Low", 0.1
    elif credit_score >= 650:
        return "Medium", 0.3
    elif credit_score >= 550:
        return "High", 0.6
    else:
        return "Very High", 0.85

def assess_loan_amount_risk(loan_amount: float, income: float) -> str:
    """Assess loan amount risk relative to income"""
    loan_to_income = loan_amount / (income / 12) if income > 0 else float('inf')
    if loan_to_income < 36:
        return "Low"
    elif loan_to_income < 60:
        return "Medium"
    else:
        return "High"

def detect_anomalies(credit_score: int, loan_amount: float, income: float, dti: float) -> Optional[str]:
    """Detect anomalies in the application"""
    anomalies = []

    if credit_score < 500:
        anomalies.append("Very low credit score")

    if dti > 0.6:
        anomalies.append("Extremely high debt-to-income ratio")

    if loan_amount > income * 5:
        anomalies.append("Loan amount significantly exceeds annual income")

    if loan_amount < 1000:
        anomalies.append("Very small loan amount")

    return ", ".join(anomalies) if anomalies else None

@app.post("/analyze-risk", response_model=RiskAnalysisResponse)
def analyze_risk(request: RiskAnalysisRequest) -> RiskAnalysisResponse:
    """Analyze financial risk"""
    try:
        monthly_income = request.income / 12
        monthly_liabilities = request.existing_liabilities / 12
        monthly_payment = calculate_monthly_payment(request.loan_amount, request.tenure_months)

        dti_ratio = calculate_dti_ratio(monthly_income, monthly_liabilities, monthly_payment)
        credit_risk, credit_risk_score = assess_credit_risk(request.credit_score)
        loan_risk = assess_loan_amount_risk(request.loan_amount, request.income)
        anomalies = detect_anomalies(
            request.credit_score, request.loan_amount, request.income, dti_ratio
        )

        base_risk = (dti_ratio * 0.4) + (credit_risk_score * 0.3) + (
            (1.0 if loan_risk == "High" else 0.5 if loan_risk == "Medium" else 0.2) * 0.3
        )

        reasoning = f"DTI: {dti_ratio:.2%}, Credit Risk: {credit_risk}, Loan Risk: {loan_risk}"

        return RiskAnalysisResponse(
            applicant_id=request.applicant_id,
            debt_to_income_ratio=dti_ratio,
            credit_score_risk_level=credit_risk,
            loan_amount_risk=loan_risk,
            anomaly_detection=anomalies,
            risk_score=round(base_risk, 3),
            reasoning=reasoning,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "RiskRulesDB MCP"}

if __name__ == "__main__":
    port = int(os.getenv("MCP_RISK_PORT", 8002))
    uvicorn.run(app, host="0.0.0.0", port=port)
