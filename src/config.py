import os
from dotenv import load_dotenv
from typing import Optional

load_dotenv()

class Config:
    """Application configuration"""

    # API Settings
    FASTAPI_HOST: str = os.getenv("FASTAPI_HOST", "0.0.0.0")
    FASTAPI_PORT: int = int(os.getenv("FASTAPI_PORT", 8000))

    # MCP Server Ports
    MCP_APPLICANT_PORT: int = int(os.getenv("MCP_APPLICANT_PORT", 8001))
    MCP_RISK_PORT: int = int(os.getenv("MCP_RISK_PORT", 8002))
    MCP_DECISION_PORT: int = int(os.getenv("MCP_DECISION_PORT", 8003))
    MCP_NOTIFICATION_PORT: int = int(os.getenv("MCP_NOTIFICATION_PORT", 8004))

    # LLM Configuration
    ANTHROPIC_API_KEY: str = os.getenv("ANTHROPIC_API_KEY", "")
    LLM_MODEL: str = "claude-sonnet-4-6"

    # Environment
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    DEBUG: bool = ENVIRONMENT == "development"

    # Business Rules
    MIN_CREDIT_SCORE_APPROVED: int = 650
    MIN_CREDIT_SCORE_REVIEW: int = 550
    MAX_DTI_RATIO_APPROVED: float = 0.43
    MAX_DTI_RATIO_REVIEW: float = 0.50
    MIN_INCOME: float = 15000  # Annual minimum
    MIN_EMPLOYMENT_STABILITY_SCORE: float = 0.6

    # Risk Thresholds
    HIGH_RISK_THRESHOLD: float = 0.7
    MEDIUM_RISK_THRESHOLD: float = 0.4

    @classmethod
    def validate(cls) -> bool:
        """Validate required configuration"""
        if not cls.ANTHROPIC_API_KEY:
            raise ValueError("ANTHROPIC_API_KEY is not set")
        return True

config = Config()
