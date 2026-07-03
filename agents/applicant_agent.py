"""
Applicant Profile Agent
Analyzes applicant information and financial stability
"""
import httpx
from src.logger import setup_logger
from src.models import LoanApplicationRequest, ApplicantProfile
from typing import Dict, Any

logger = setup_logger(__name__)

class ApplicantProfileAgent:
    def __init__(self, mcp_server_url: str = "http://localhost:8001"):
        self.mcp_server_url = mcp_server_url
        self.client = httpx.AsyncClient()

    async def analyze(self, application: LoanApplicationRequest) -> ApplicantProfile:
        """Analyze applicant profile using MCP server"""
        try:
            logger.info(f"Analyzing profile for applicant {application.applicant_id}")

            payload = {
                "applicant_id": application.applicant_id,
                "age": application.age,
                "income": application.income,
                "employment_type": application.employment_type,
            }

            response = await self.client.post(
                f"{self.mcp_server_url}/analyze-profile",
                json=payload,
                timeout=10.0,
            )
            response.raise_for_status()
            profile_data = response.json()

            profile = ApplicantProfile(**profile_data)
            logger.info(f"Profile analysis completed: {profile}")
            return profile

        except httpx.HTTPError as e:
            logger.error(f"MCP server error: {e}")
            raise
        except Exception as e:
            logger.error(f"Error analyzing profile: {e}")
            raise

    async def close(self):
        """Close HTTP client"""
        await self.client.aclose()
