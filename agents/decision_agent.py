"""
Loan Decision Agent
Makes final loan approval decisions based on all analysis
"""
import httpx
from src.logger import setup_logger
from src.models import LoanDecision, ApplicantProfile, FinancialRiskAnalysis
from typing import Dict, Any

logger = setup_logger(__name__)

class LoanDecisionAgent:
    def __init__(self, mcp_server_url: str = "http://localhost:8003"):
        self.mcp_server_url = mcp_server_url
        self.client = httpx.AsyncClient()

    async def decide(
        self,
        applicant_id: str,
        credit_score: int,
        profile: ApplicantProfile,
        risk_analysis: FinancialRiskAnalysis,
    ) -> LoanDecision:
        """Make loan decision using MCP server"""
        try:
            logger.info(f"Making loan decision for applicant {applicant_id}")

            payload = {
                "applicant_id": applicant_id,
                "credit_score": credit_score,
                "income_stability_score": profile.income_stability_score,
                "employment_risk": profile.employment_risk,
                "debt_to_income_ratio": risk_analysis.debt_to_income_ratio,
                "credit_score_risk_level": risk_analysis.credit_score_risk_level,
                "loan_amount_risk": risk_analysis.loan_amount_risk,
                "risk_score": risk_analysis.risk_score,
                "anomaly_detection": risk_analysis.anomaly_detection,
            }

            response = await self.client.post(
                f"{self.mcp_server_url}/synthesize-decision",
                json=payload,
                timeout=10.0,
            )
            response.raise_for_status()
            decision_data = response.json()

            decision = LoanDecision(**decision_data)
            logger.info(f"Decision made: {decision.classification}")
            return decision

        except httpx.HTTPError as e:
            logger.error(f"MCP server error: {e}")
            raise
        except Exception as e:
            logger.error(f"Error making decision: {e}")
            raise

    async def close(self):
        """Close HTTP client"""
        await self.client.aclose()
