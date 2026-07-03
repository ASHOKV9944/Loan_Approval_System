"""
MCP Server: NotificationSystem
Handles compliance actions and notification delivery
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import uvicorn
import os
import uuid

app = FastAPI(title="NotificationSystem MCP Server")

class ComplianceActionRequest(BaseModel):
    applicant_id: str
    decision: str  # APPROVED, REJECTED, MANUAL_REVIEW
    decision_explanation: str
    risk_score: float

class ComplianceActionResponse(BaseModel):
    case_id: str
    applicant_id: str
    action_taken: str
    notification_sent: bool
    timestamp: datetime
    summary: str

def generate_case_id() -> str:
    """Generate unique case ID"""
    return f"CASE-{datetime.now().strftime('%Y%m%d')}-{str(uuid.uuid4())[:8].upper()}"

def determine_action(decision: str) -> str:
    """Determine compliance action based on decision"""
    actions = {
        "APPROVED": "Create loan account, generate offer letter, schedule funding",
        "REJECTED": "Send rejection notice, document reason codes, update application record",
        "MANUAL_REVIEW": "Route to loan officer, send pending notification to applicant",
    }
    return actions.get(decision, "Log decision and monitor for compliance")

def create_notification_message(decision: str, applicant_id: str) -> str:
    """Create notification message"""
    messages = {
        "APPROVED": f"Congratulations! Your loan application {applicant_id} has been approved. Please check your account for details.",
        "REJECTED": f"We regret to inform you that your loan application {applicant_id} has been declined. Contact support for more information.",
        "MANUAL_REVIEW": f"Your loan application {applicant_id} is under review. We will contact you within 2 business days.",
    }
    return messages.get(decision, "Your application is being processed")

@app.post("/execute-compliance", response_model=ComplianceActionResponse)
def execute_compliance_action(request: ComplianceActionRequest) -> ComplianceActionResponse:
    """Execute compliance action and send notifications"""
    try:
        case_id = generate_case_id()
        action = determine_action(request.decision)
        notification_msg = create_notification_message(request.decision, request.applicant_id)

        summary = f"Decision: {request.decision}. Risk Score: {request.risk_score:.2%}. "
        summary += f"Action: {action}. Notification: {notification_msg}"

        return ComplianceActionResponse(
            case_id=case_id,
            applicant_id=request.applicant_id,
            action_taken=action,
            notification_sent=True,
            timestamp=datetime.now(),
            summary=summary,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "NotificationSystem MCP"}

if __name__ == "__main__":
    port = int(os.getenv("MCP_NOTIFICATION_PORT", 8004))
    uvicorn.run(app, host="0.0.0.0", port=port)
