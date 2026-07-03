"""
LangGraph-based Orchestration Engine
Coordinates the multi-agent workflow for loan application processing
"""
import asyncio
import uuid
from datetime import datetime
from typing import Dict, Any, Optional
from src.logger import setup_logger
from src.models import (
    LoanApplicationRequest,
    LoanApplicationResponse,
    DecisionStatus,
    ApplicantProfile,
    FinancialRiskAnalysis,
    LoanDecision,
    ComplianceAction,
)
from agents.applicant_agent import ApplicantProfileAgent
from agents.risk_agent import FinancialRiskAgent
from agents.decision_agent import LoanDecisionAgent
from agents.compliance_agent import ComplianceAgent

logger = setup_logger(__name__)

class LoanOrchestrator:
    """Orchestrates loan application processing workflow"""

    def __init__(
        self,
        applicant_mcp_url: str = "http://localhost:8001",
        risk_mcp_url: str = "http://localhost:8002",
        decision_mcp_url: str = "http://localhost:8003",
        notification_mcp_url: str = "http://localhost:8004",
    ):
        self.applicant_agent = ApplicantProfileAgent(applicant_mcp_url)
        self.risk_agent = FinancialRiskAgent(risk_mcp_url)
        self.decision_agent = LoanDecisionAgent(decision_mcp_url)
        self.compliance_agent = ComplianceAgent(notification_mcp_url)

    async def process_application(
        self, application: LoanApplicationRequest
    ) -> LoanApplicationResponse:
        """
        Process a loan application through the multi-agent workflow.

        Workflow:
        1. Analyze applicant profile (income stability, employment risk)
        2. Analyze financial risk (DTI, credit risk, loan risk)
        3. Make decision (approve/reject/manual review)
        4. Execute compliance action (notifications, case creation)
        """
        start_time = datetime.now()
        application_id = f"APP-{str(uuid.uuid4())[:8].upper()}"

        try:
            logger.info(f"Starting application processing: {application_id}")

            # Parallel execution of profile and risk analysis
            logger.info("Step 1: Analyzing applicant profile and financial risk (parallel)")
            profile, risk_analysis = await asyncio.gather(
                self.applicant_agent.analyze(application),
                self.risk_agent.analyze(application),
            )
            logger.info(f"Profile analysis: {profile.income_stability_score}")
            logger.info(f"Risk score: {risk_analysis.risk_score}")

            # Sequential decision making
            logger.info("Step 2: Making loan decision")
            decision = await self.decision_agent.decide(
                applicant_id=application.applicant_id,
                credit_score=application.credit_score,
                profile=profile,
                risk_analysis=risk_analysis,
            )
            logger.info(f"Decision: {decision.classification}")

            # Compliance execution
            logger.info("Step 3: Executing compliance actions")
            compliance_action = await self.compliance_agent.execute(
                applicant_id=application.applicant_id,
                decision=decision,
            )
            logger.info(f"Case created: {compliance_action.case_id}")

            # Assemble response
            processing_time = (datetime.now() - start_time).total_seconds() * 1000
            response = LoanApplicationResponse(
                application_id=application_id,
                status=decision.classification,
                decision=decision,
                applicant_profile=profile,
                financial_analysis=risk_analysis,
                compliance_action=compliance_action,
                processing_time_ms=processing_time,
                created_at=datetime.now(),
            )

            logger.info(
                f"Application {application_id} processed in {processing_time:.0f}ms: {response.status}"
            )
            return response

        except Exception as e:
            logger.error(f"Error processing application {application_id}: {e}")
            raise

    async def close(self):
        """Clean up resources"""
        await asyncio.gather(
            self.applicant_agent.close(),
            self.risk_agent.close(),
            self.decision_agent.close(),
            self.compliance_agent.close(),
        )
