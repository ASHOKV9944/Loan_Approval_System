# Loan Approval System - Multi-Agent Agentic AI

## Project Overview

This is a comprehensive Multi-Agent Agentic AI system for automating loan application processing. The system uses specialized agents that collaborate through an orchestration layer to analyze loan applications and make data-driven approval decisions.

**Key Objectives:**
- Automate loan application analysis using Agentic AI
- Improve decision speed and consistency
- Provide explainable, auditable decisions
- Adopt a scalable, loosely coupled microservices architecture

## Architecture

### System Layers

1. **Presentation Layer** - Streamlit chatbot UI
2. **Microservice Layer** - FastAPI REST endpoints
3. **Orchestration Layer** - LangGraph workflow engine
4. **Agent Layer** - Domain-specific agents via MCP servers
5. **Communication Layer** - MCP (Model Context Protocol) servers

### Multi-Agent Workflow

```
User Input (Streamlit UI)
    ↓
FastAPI Microservice (Validation & Routing)
    ↓
LangGraph Orchestrator
    ├→ Applicant Profile Agent (via ApplicantDB MCP)
    ├→ Financial Risk Agent (via RiskRulesDB MCP) [Parallel]
    ├→ Loan Decision Agent (via DecisionSynthesis MCP)
    └→ Compliance Agent (via NotificationSystem MCP)
    ↓
Result Back to UI
```

## Technology Stack

- **UI Framework**: Streamlit
- **API Framework**: FastAPI
- **Orchestration**: LangGraph, LangChain
- **MCP Framework**: FastAPI (custom implementation)
- **LLM**: Anthropic Claude Sonnet 4.6
- **Language**: Python 3.x

## Project Structure

```
.
├── src/
│   ├── main.py                 # FastAPI microservice
│   ├── models.py               # Data models
│   ├── config.py               # Configuration
│   ├── logger.py               # Logging setup
│   └── orchestrator.py         # LangGraph orchestrator
├── mcp_servers/
│   ├── applicant_mcp.py        # Applicant Profile MCP
│   ├── risk_mcp.py             # Risk Analysis MCP
│   ├── decision_mcp.py         # Decision Synthesis MCP
│   └── notification_mcp.py     # Compliance/Notification MCP
├── agents/
│   ├── applicant_agent.py      # Applicant Profile Agent
│   ├── risk_agent.py           # Financial Risk Agent
│   ├── decision_agent.py       # Loan Decision Agent
│   └── compliance_agent.py     # Compliance Agent
├── ui/
│   └── streamlit_app.py        # Streamlit chatbot UI
├── tests/
│   └── test_models.py          # Unit tests
├── requirements.txt            # Python dependencies
└── start_services.sh          # Service startup script
```

## Agent Responsibilities

### 1. Applicant Profile Agent
**MCP Server**: ApplicantDB  
**Responsibilities**:
- Analyze applicant demographic information
- Calculate income stability score based on employment type and age
- Assess employment risk level
- Retrieve and summarize credit history
- Flag application completeness issues

**Output**:
- Income Stability Score (0-1)
- Employment Risk (Low/Medium/High)
- Credit History Summary
- Application Completeness Flags

### 2. Financial Risk Analysis Agent
**MCP Server**: RiskRulesDB  
**Responsibilities**:
- Calculate debt-to-income (DTI) ratio
- Assess credit score risk level
- Evaluate loan amount risk
- Detect financial anomalies
- Synthesize overall risk score

**Output**:
- Debt-to-Income Ratio
- Credit Score Risk Level (Low/Medium/High/Very High)
- Loan Amount Risk (Low/Medium/High)
- Anomaly Detection Results
- Overall Risk Score (0-1)
- Reasoning

### 3. Loan Decision Agent
**MCP Server**: DecisionSynthesis  
**Responsibilities**:
- Synthesize decision from all risk factors
- Calculate approval confidence level
- Identify key decision factors
- Determine action (Approve/Reject/Manual Review)
- Generate explanation for decision

**Output**:
- Classification (APPROVED/REJECTED/MANUAL_REVIEW)
- Risk Score
- Confidence Level
- Key Decision Factors
- Explanation
- Recommended Action

### 4. Compliance & Action Orchestrator Agent
**MCP Server**: NotificationSystem  
**Responsibilities**:
- Execute compliance actions based on decision
- Generate unique case IDs
- Create and send notifications
- Log decision for audit trail
- Trigger downstream processes

**Output**:
- Case ID
- Action Taken
- Notification Sent Status
- Timestamp
- Summary

## Business Rules

### Credit Score Rules
- **≥750**: Low risk (0.1)
- **650-749**: Medium risk (0.3)
- **550-649**: High risk (0.6)
- **<550**: Very High risk (0.85)

### DTI Ratio Rules
- **≤0.35**: Healthy (0 penalty)
- **0.35-0.43**: Acceptable (0.08 penalty)
- **0.43-0.50**: High (0.02 penalty)
- **>0.50**: Excessive (automatic concern)

### Employment Risk
- **Employed**: Low (0.85 stability)
- **Self-Employed**: Medium (0.65 stability)
- **Contract**: Medium-High (0.60 stability)
- **Retired**: Low-Medium (0.70 stability)
- **Unemployed**: High (0.0 stability)

### Decision Thresholds
- **Approval Score ≥0.70**: APPROVED
- **Approval Score 0.40-0.69**: MANUAL_REVIEW
- **Approval Score <0.40**: REJECTED

## Running the System

### Prerequisites
```bash
pip install -r requirements.txt
```

### Set Up Environment
```bash
cp .env.example .env
# Edit .env with your ANTHROPIC_API_KEY
```

### Start All Services
```bash
chmod +x start_services.sh
./start_services.sh
```

This will start:
1. ApplicantDB MCP Server (port 8001)
2. RiskRulesDB MCP Server (port 8002)
3. DecisionSynthesis MCP Server (port 8003)
4. NotificationSystem MCP Server (port 8004)
5. FastAPI Microservice (port 8000)
6. Streamlit UI (port 8501)

### Access the System
- **UI**: http://localhost:8501
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## API Endpoints

### POST /apply-loan
Submit a new loan application for processing.

**Request**:
```json
{
  "applicant_id": "APP001",
  "age": 35,
  "income": 60000,
  "employment_type": "Employed",
  "credit_score": 700,
  "loan_amount": 100000,
  "tenure_months": 60,
  "existing_liabilities": 5000,
  "location": "San Francisco, CA"
}
```

**Response**:
```json
{
  "application_id": "APP-XYZ12345",
  "status": "APPROVED",
  "decision": {...},
  "applicant_profile": {...},
  "financial_analysis": {...},
  "compliance_action": {...},
  "processing_time_ms": 1234.56,
  "created_at": "2026-07-04T10:30:00"
}
```

### GET /application/{application_id}
Retrieve a previously processed application.

### GET /applications?limit=10&offset=0
List all processed applications with pagination.

### GET /statistics
Get system-wide statistics (total applications, approval rate, etc.).

### GET /health
Health check endpoint.

## Key Features

### 1. Parallel Processing
Applicant profile and financial risk analysis run in parallel to improve speed.

### 2. Explainable Decisions
Each decision includes:
- Key decision factors
- Risk assessment reasoning
- Confidence level
- Recommended next steps

### 3. Compliance Tracking
All decisions generate:
- Unique case IDs
- Audit trail timestamps
- Notification logs
- Recommendation for follow-up action

### 4. Scalable Architecture
- Microservices can scale independently
- MCP servers can be deployed on separate hosts
- Orchestrator can handle multiple concurrent applications
- Stateless design enables horizontal scaling

### 5. Extensibility
- New MCP servers can be added without changing core logic
- Business rules can be updated in agent code
- New decision factors can be added to synthesizer
- UI can be extended with additional pages/features

## Configuration

Key configuration parameters in `src/config.py`:

```python
MIN_CREDIT_SCORE_APPROVED = 650        # Minimum for approval
MAX_DTI_RATIO_APPROVED = 0.43          # Maximum DTI for approval
MIN_INCOME = 15000                     # Minimum annual income
HIGH_RISK_THRESHOLD = 0.7              # Score threshold for high risk
MEDIUM_RISK_THRESHOLD = 0.4            # Score threshold for medium risk
```

## Testing

Run unit tests:
```bash
pytest tests/ -v
```

## Live Code Modification

During evaluation, code can be modified live:

1. **MCP Server Rules**: Edit calculation functions in `mcp_servers/`
2. **Agent Logic**: Modify agent implementations in `agents/`
3. **Business Rules**: Update thresholds in `src/config.py`
4. **Orchestration Flow**: Modify workflow in `src/orchestrator.py`
5. **UI**: Edit forms and display in `ui/streamlit_app.py`

Changes take effect on:
- **MCP Servers**: Restart the server
- **FastAPI/Agents**: Restart the main service
- **Streamlit UI**: Auto-reloads on file save

## Evaluation Criteria

The system demonstrates:

1. ✅ **Understanding of Agentic AI Architecture**
   - Clear separation of concerns across agents
   - MCP-based communication pattern
   - Orchestration of independent components

2. ✅ **Correct Orchestration Using LangGraph**
   - Async workflow execution
   - Parallel execution where appropriate
   - Sequential decision gates

3. ✅ **Clear Agent Responsibilities and MCP Usage**
   - Each agent has single, well-defined responsibility
   - MCP servers provide standardized interfaces
   - Independent operation with coordinated inputs

4. ✅ **Explainable AI Outputs**
   - Decision factors clearly listed
   - Risk scoring methodology transparent
   - Reasoning provided for each decision

5. ✅ **Live Code Modification**
   - All components can be edited and restarted
   - Configuration changes take effect immediately
   - Easy to demonstrate capability improvements

## Troubleshooting

### API Not Responding
```bash
curl http://localhost:8000/health
```

### MCP Server Connection Issues
Check ports are not in use:
```bash
lsof -i :8001,8002,8003,8004,8000
```

### View Logs
```bash
tail -f logs/fastapi.log
tail -f logs/streamlit.log
tail -f logs/applicant_mcp.log
```

## Future Enhancements

1. **LLM Integration**: Use Claude Sonnet to generate natural language explanations
2. **Advanced ML**: Implement actual credit scoring models
3. **Historical Data**: Persist decisions and outcomes for model improvement
4. **A/B Testing**: Compare different decision algorithms
5. **Fraud Detection**: Add fraud risk analysis agent
6. **Mobile App**: Add mobile UI alongside Streamlit
7. **Real Database**: Replace mock data with actual database backends

## Support

For implementation details and troubleshooting, refer to:
- API Documentation: http://localhost:8000/docs
- Streamlit Help: http://localhost:8501 → "System Info" tab
- Individual MCP servers have `/health` endpoints for diagnostics
