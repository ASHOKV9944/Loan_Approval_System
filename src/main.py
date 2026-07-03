"""
FastAPI Microservice Layer
Main REST API for loan application submission and processing
"""
from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import asyncio
from typing import Dict, Any

from src.config import config
from src.logger import setup_logger
from src.models import (
    LoanApplicationRequest,
    LoanApplicationResponse,
    DecisionStatus,
)
from src.orchestrator import LoanOrchestrator
from typing import Optional

logger = setup_logger(__name__)

# Global orchestrator instance
orchestrator: Optional[LoanOrchestrator] = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifecycle"""
    global orchestrator
    logger.info("Starting application...")
    orchestrator = LoanOrchestrator()
    yield
    logger.info("Shutting down application...")
    await orchestrator.close()

app = FastAPI(
    title="Loan Approval System",
    description="Multi-Agent Agentic AI Loan Approval System",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Application state
applications: Dict[str, LoanApplicationResponse] = {}

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "Loan Approval System",
        "environment": config.ENVIRONMENT,
    }

@app.post("/apply-loan", response_model=LoanApplicationResponse)
async def apply_for_loan(request: LoanApplicationRequest) -> LoanApplicationResponse:
    """
    Submit a loan application for processing.

    The application is processed through a multi-agent workflow:
    1. Applicant Profile Analysis
    2. Financial Risk Analysis
    3. Loan Decision Making
    4. Compliance Action Execution
    """
    try:
        if not orchestrator:
            raise HTTPException(status_code=500, detail="Orchestrator not initialized")

        logger.info(f"Received loan application from {request.applicant_id}")

        # Process application through orchestrator
        response = await orchestrator.process_application(request)

        # Store application result
        applications[response.application_id] = response

        logger.info(f"Application {response.application_id} processed successfully")
        return response

    except Exception as e:
        logger.error(f"Error processing application: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/application/{application_id}", response_model=LoanApplicationResponse)
def get_application(application_id: str) -> LoanApplicationResponse:
    """Retrieve a processed loan application"""
    if application_id not in applications:
        raise HTTPException(status_code=404, detail=f"Application {application_id} not found")

    return applications[application_id]

@app.get("/applications")
def list_applications(limit: int = 10, offset: int = 0) -> Dict[str, Any]:
    """List all processed applications with pagination"""
    app_list = list(applications.values())
    total = len(app_list)
    items = app_list[offset : offset + limit]

    return {
        "total": total,
        "limit": limit,
        "offset": offset,
        "items": items,
    }

@app.get("/statistics")
def get_statistics() -> Dict[str, Any]:
    """Get statistics on processed applications"""
    statuses = {}
    for app in applications.values():
        status = app.status.value
        statuses[status] = statuses.get(status, 0) + 1

    avg_risk = (
        sum(app.decision.risk_score for app in applications.values()) / len(applications)
        if applications
        else 0
    )
    avg_processing_time = (
        sum(app.processing_time_ms for app in applications.values()) / len(applications)
        if applications
        else 0
    )

    return {
        "total_applications": len(applications),
        "by_status": statuses,
        "average_risk_score": round(avg_risk, 3),
        "average_processing_time_ms": round(avg_processing_time, 2),
    }

if __name__ == "__main__":
    import uvicorn
    config.validate()
    uvicorn.run(
        app,
        host=config.FASTAPI_HOST,
        port=config.FASTAPI_PORT,
        log_level=config.LOG_LEVEL.lower(),
    )
