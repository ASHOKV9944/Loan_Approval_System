"""
MCP Server: ApplicantDB
Handles applicant profile analysis and employment verification
"""
import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict, Any
import uvicorn
import os

app = FastAPI(title="ApplicantDB MCP Server")

class ApplicantProfileRequest(BaseModel):
    applicant_id: str
    age: int
    income: float
    employment_type: str

class ApplicantProfileResponse(BaseModel):
    applicant_id: str
    income_stability_score: float
    employment_risk: str
    credit_history_summary: str
    application_completeness: float
    flags: Optional[Dict[str, Any]] = None

def calculate_income_stability(employment_type: str, age: int) -> float:
    """Calculate income stability score based on employment type"""
    stability_scores = {
        "Employed": 0.85,
        "Self-Employed": 0.65,
        "Retired": 0.70,
        "Contract": 0.60,
        "Unemployed": 0.0,
    }

    base_score = stability_scores.get(employment_type, 0.5)

    if age < 25:
        base_score *= 0.85
    elif age > 60:
        base_score *= 0.90

    return round(min(base_score, 1.0), 3)

def classify_employment_risk(employment_type: str, income: float) -> str:
    """Classify employment risk level"""
    if employment_type == "Employed":
        return "Low"
    elif employment_type in ["Self-Employed", "Contract"]:
        return "Medium" if income > 50000 else "High"
    elif employment_type == "Retired":
        return "Low"
    else:
        return "High"

def get_credit_history_summary(applicant_id: str) -> str:
    """Mock credit history lookup"""
    histories = {
        "APP001": "Good payment history, no defaults",
        "APP002": "Some missed payments 2 years ago, recovered",
        "APP003": "Multiple recent delinquencies",
        "APP004": "Excellent credit record, 10+ years",
    }
    return histories.get(applicant_id, "New to credit system")

@app.post("/analyze-profile", response_model=ApplicantProfileResponse)
def analyze_profile(request: ApplicantProfileRequest) -> ApplicantProfileResponse:
    """Analyze applicant profile"""
    try:
        income_stability = calculate_income_stability(request.employment_type, request.age)
        employment_risk = classify_employment_risk(request.employment_type, request.income)
        credit_summary = get_credit_history_summary(request.applicant_id)

        flags = {}
        if request.age < 22:
            flags["young_applicant"] = True
        if request.income < 20000:
            flags["low_income"] = True
        if request.employment_type == "Unemployed":
            flags["no_employment"] = True

        return ApplicantProfileResponse(
            applicant_id=request.applicant_id,
            income_stability_score=income_stability,
            employment_risk=employment_risk,
            credit_history_summary=credit_summary,
            application_completeness=0.95,
            flags=flags if flags else None,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "ApplicantDB MCP"}

if __name__ == "__main__":
    port = int(os.getenv("MCP_APPLICANT_PORT", 8001))
    uvicorn.run(app, host="0.0.0.0", port=port)
