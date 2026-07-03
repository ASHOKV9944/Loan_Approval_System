"""
Financial Risk Analysis Agent
Evaluates financial risk and anomalies in loan applications
"""
import httpx
from src.logger import setup_logger
from src.models import LoanApplicationRequest, FinancialRiskAnalysis
from typing import Dict, Any

logger = setup_logger(__name__)

class FinancialRiskAgent:
    def __init__(self, mcp_server_url: str = "http://localhost:8002"):
        self.mcp_server_url = mcp_server_url
        self.client = httpx.AsyncClient()

    async def analyze(self, application: LoanApplicationRequest) -> FinancialRiskAnalysis:
        """Analyze financial risk using MCP server"""
        try:
            logger.info(f"Analyzing financial risk for applicant {application.applicant_id}")

            payload = {
                "applicant_id": application.applicant_id,
                "income": application.income,
                "existing_liabilities": application.existing_liabilities,
                "loan_amount": application.loan_amount,
                "tenure_months": application.tenure_months,
                "credit_score": application.credit_score,
            }

            response = await self.client.post(
                f"{self.mcp_server_url}/analyze-risk",
                json=payload,
                timeout=10.0,
            )
            response.raise_for_status()
            risk_data = response.json()

            risk_analysis = FinancialRiskAnalysis(**risk_data)
            logger.info(f"Risk analysis completed: {risk_analysis}")
            return risk_analysis

        except httpx.HTTPError as e:
            logger.error(f"MCP server error: {e}")
            raise
        except Exception as e:
            logger.error(f"Error analyzing risk: {e}")
            raise

    async def close(self):
        """Close HTTP client"""
        await self.client.aclose()
