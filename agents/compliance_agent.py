"""
Compliance & Action Orchestrator Agent
Executes compliance actions and triggers notifications
"""
import httpx
from src.logger import setup_logger
from src.models import ComplianceAction, LoanDecision
from typing import Dict, Any

logger = setup_logger(__name__)

class ComplianceAgent:
    def __init__(self, mcp_server_url: str = "http://localhost:8004"):
        self.mcp_server_url = mcp_server_url
        self.client = httpx.AsyncClient()

    async def execute(
        self,
        applicant_id: str,
        decision: LoanDecision,
    ) -> ComplianceAction:
        """Execute compliance action using MCP server"""
        try:
            logger.info(f"Executing compliance action for applicant {applicant_id}")

            payload = {
                "applicant_id": applicant_id,
                "decision": decision.classification.value,
                "decision_explanation": decision.explanation,
                "risk_score": decision.risk_score,
            }

            response = await self.client.post(
                f"{self.mcp_server_url}/execute-compliance",
                json=payload,
                timeout=10.0,
            )
            response.raise_for_status()
            action_data = response.json()

            # Convert string timestamp back to datetime
            from datetime import datetime
            if isinstance(action_data.get("timestamp"), str):
                action_data["timestamp"] = datetime.fromisoformat(action_data["timestamp"])

            action = ComplianceAction(**action_data)
            logger.info(f"Compliance action executed: {action.case_id}")
            return action

        except httpx.HTTPError as e:
            logger.error(f"MCP server error: {e}")
            raise
        except Exception as e:
            logger.error(f"Error executing compliance action: {e}")
            raise

    async def close(self):
        """Close HTTP client"""
        await self.client.aclose()
