# System Architecture - Loan Approval System

## High-Level Architecture Diagram

```
┌──────────────────────────────────────────────────────────────────────┐
│                        PRESENTATION LAYER                           │
│                     Streamlit Chatbot UI                            │
│  ┌────────────────┐  ┌──────────────┐  ┌────────────────────┐      │
│  │ Submit Form    │  │ Check Status │  │ Dashboard & Info   │      │
│  └────────────────┘  └──────────────┘  └────────────────────┘      │
└────────────────────────────┬─────────────────────────────────────────┘
                             │
                             ▼
┌──────────────────────────────────────────────────────────────────────┐
│                      MICROSERVICE LAYER                             │
│                  FastAPI REST Endpoints                            │
│  ┌────────────────────────────────────────────────────────────┐   │
│  │ POST /apply-loan                                           │   │
│  │ GET /application/{id}                                      │   │
│  │ GET /applications                                          │   │
│  │ GET /statistics                                            │   │
│  │ GET /health                                                │   │
│  └────────────────────────────────────────────────────────────┘   │
└────────────────────────────┬─────────────────────────────────────────┘
                             │
                             ▼
┌──────────────────────────────────────────────────────────────────────┐
│                    ORCHESTRATION LAYER                              │
│            LangGraph-based Workflow Orchestrator                    │
│                                                                     │
│  ┌──────────────────────────────────────────────────────────┐     │
│  │ async def process_application()                          │     │
│  │   1. Parallel: Profile + Risk Analysis                   │     │
│  │   2. Sequential: Decision Making                         │     │
│  │   3. Sequential: Compliance Execution                    │     │
│  └──────────────────────────────────────────────────────────┘     │
└────────────────┬──────────────────────────────────────────────┬────┘
                 │                                              │
                 ▼                                              ▼
┌──────────────────────────────┐          ┌──────────────────────────┐
│    AGENT LAYER               │          │  COMMUNICATION LAYER    │
│                              │          │                          │
│ ┌────────────────────────┐   │          │ ┌────────────────────┐  │
│ │ Applicant Profile      │   │◄────────►│ │ ApplicantDB MCP    │  │
│ │ - Income Stability     │   │          │ │ (Port 8001)        │  │
│ │ - Employment Risk      │   │          │ └────────────────────┘  │
│ └────────────────────────┘   │          │                          │
│                              │          │ ┌────────────────────┐  │
│ ┌────────────────────────┐   │          │ │ RiskRulesDB MCP    │  │
│ │ Financial Risk         │   │◄────────►│ │ (Port 8002)        │  │
│ │ - DTI Calculation      │   │          │ └────────────────────┘  │
│ │ - Risk Scoring         │   │          │                          │
│ └────────────────────────┘   │          │ ┌────────────────────┐  │
│                              │          │ │ DecisionSynthesis  │  │
│ ┌────────────────────────┐   │          │ │ MCP (Port 8003)    │  │
│ │ Loan Decision          │   │◄────────►│ └────────────────────┘  │
│ │ - Synthesize Decision  │   │          │                          │
│ │ - Calculate Confidence │   │          │ ┌────────────────────┐  │
│ └────────────────────────┘   │          │ │ NotificationSystem │  │
│                              │          │ │ MCP (Port 8004)    │  │
│ ┌────────────────────────┐   │          │ └────────────────────┘  │
│ │ Compliance & Action    │   │◄────────►│                          │
│ │ - Execute Actions      │   │          │                          │
│ │ - Send Notifications   │   │          │                          │
│ └────────────────────────┘   │          │                          │
└──────────────────────────────┘          └──────────────────────────┘
```

## Data Flow

### Application Submission Flow

```
1. User fills form in Streamlit UI
   ├─ Input validation
   └─ JSON serialization

2. POST request to FastAPI (/apply-loan)
   ├─ Pydantic validation
   ├─ Request logging
   └─ Route to orchestrator

3. Orchestrator receives LoanApplicationRequest
   ├─ Generate application_id
   └─ Start timer

4. PARALLEL EXECUTION:
   ├─ ApplicantProfileAgent.analyze()
   │  └─ HTTP call to ApplicantDB MCP (8001)
   │     ├─ Calculate income_stability_score
   │     ├─ Classify employment_risk
   │     ├─ Get credit_history_summary
   │     └─ Return ApplicantProfile
   │
   └─ FinancialRiskAgent.analyze()
      └─ HTTP call to RiskRulesDB MCP (8002)
         ├─ Calculate DTI ratio
         ├─ Assess credit risk
         ├─ Evaluate loan amount risk
         ├─ Detect anomalies
         └─ Return FinancialRiskAnalysis

5. SEQUENTIAL DECISION:
   ├─ LoanDecisionAgent.decide()
   │  └─ HTTP call to DecisionSynthesis MCP (8003)
   │     ├─ Synthesize factors
   │     ├─ Calculate approval_score
   │     ├─ Classify decision (APPROVED/REJECTED/MANUAL_REVIEW)
   │     └─ Return LoanDecision
   │
   └─ ComplianceAgent.execute()
      └─ HTTP call to NotificationSystem MCP (8004)
         ├─ Generate case_id
         ├─ Create notification message
         └─ Return ComplianceAction

6. Orchestrator assembles response
   ├─ Calculate processing_time_ms
   ├─ Set created_at timestamp
   └─ Return LoanApplicationResponse

7. FastAPI stores and returns response
   └─ Streamed back to Streamlit UI

8. UI displays results
   ├─ Decision badge
   ├─ Risk visualization
   ├─ Decision factors
   └─ Next steps
```

## Component Interactions

### Orchestrator to Agents
```
Orchestrator (src/orchestrator.py)
    │
    ├─► ApplicantProfileAgent (agents/applicant_agent.py)
    │   └─► ApplicantDB MCP Server (mcp_servers/applicant_mcp.py)
    │       ├─ calculate_income_stability()
    │       ├─ classify_employment_risk()
    │       └─ get_credit_history_summary()
    │
    ├─► FinancialRiskAgent (agents/risk_agent.py)
    │   └─► RiskRulesDB MCP Server (mcp_servers/risk_mcp.py)
    │       ├─ calculate_dti_ratio()
    │       ├─ assess_credit_risk()
    │       ├─ assess_loan_amount_risk()
    │       └─ detect_anomalies()
    │
    ├─► LoanDecisionAgent (agents/decision_agent.py)
    │   └─► DecisionSynthesis MCP Server (mcp_servers/decision_mcp.py)
    │       └─ synthesize_decision()
    │
    └─► ComplianceAgent (agents/compliance_agent.py)
        └─► NotificationSystem MCP Server (mcp_servers/notification_mcp.py)
            ├─ generate_case_id()
            └─ create_notification_message()
```

## Data Models

### Request Model (LoanApplicationRequest)
```
LoanApplicationRequest
├── applicant_id: str
├── age: int (18-100)
├── income: float (>0)
├── employment_type: str
├── credit_score: int (300-850)
├── loan_amount: float (>0)
├── tenure_months: int (>0)
├── existing_liabilities: float (≥0)
└── location: str
```

### Response Models

```
LoanApplicationResponse
├── application_id: str
├── status: DecisionStatus (APPROVED|REJECTED|MANUAL_REVIEW)
├── decision: LoanDecision
│   ├── classification: DecisionStatus
│   ├── risk_score: float
│   ├── confidence_level: float
│   ├── key_decision_factors: List[str]
│   ├── explanation: str
│   └── recommended_action: str
├── applicant_profile: ApplicantProfile
│   ├── income_stability_score: float
│   ├── employment_risk: str
│   ├── credit_history_summary: str
│   ├── application_completeness: float
│   └── flags: Dict
├── financial_analysis: FinancialRiskAnalysis
│   ├── debt_to_income_ratio: float
│   ├── credit_score_risk_level: str
│   ├── loan_amount_risk: str
│   ├── anomaly_detection: str
│   ├── risk_score: float
│   └── reasoning: str
├── compliance_action: ComplianceAction
│   ├── case_id: str
│   ├── action_taken: str
│   ├── notification_sent: bool
│   ├── timestamp: datetime
│   └── summary: str
├── processing_time_ms: float
└── created_at: datetime
```

## Request-Response Lifecycle

```
1. HTTP Request → FastAPI
   Content-Type: application/json
   Body: LoanApplicationRequest (JSON)

2. FastAPI validates and routes
   - Pydantic validation
   - Type checking
   - Range validation

3. Orchestrator processes
   - async execution
   - parallel where possible
   - error handling

4. Agents call MCP servers
   - HTTP client instantiation
   - Timeout handling
   - Response deserialization

5. MCP servers compute
   - Business logic
   - Database queries (mocked)
   - Response serialization

6. Results bubble back
   - Agent receives response
   - Orchestrator assembles
   - FastAPI serializes

7. HTTP Response ← Client
   Content-Type: application/json
   Body: LoanApplicationResponse (JSON)
   Status: 200 OK
```

## Async/Parallel Execution

### Orchestrator Parallelization
```
async def process_application():
    # These run in parallel
    profile, risk = await asyncio.gather(
        applicant_agent.analyze(app),
        risk_agent.analyze(app),
    )
    
    # These run sequentially (depend on above results)
    decision = await decision_agent.decide(
        applicant_id,
        credit_score,
        profile,
        risk,
    )
    
    action = await compliance_agent.execute(
        applicant_id,
        decision,
    )
    
    return response
```

## Error Handling

```
Request
  ├─ Validation Error
  │  └─ Return 422 Unprocessable Entity
  │
  ├─ Orchestrator Error
  │  └─ Return 500 Internal Server Error
  │
  ├─ Agent Connection Error
  │  └─ Return 503 Service Unavailable
  │
  └─ MCP Server Error
     └─ Return 500 with agent error details
```

## Logging Architecture

```
src/logger.py
  └─ setup_logger()
      ├─ src/main.py (FastAPI logs)
      ├─ src/orchestrator.py (Workflow logs)
      ├─ agents/*.py (Agent logs)
      ├─ mcp_servers/*.py (MCP server logs)
      └─ ui/streamlit_app.py (UI logs)

Log Levels:
  ├─ INFO: Application flow, decisions made
  ├─ DEBUG: Detailed agent execution
  ├─ WARNING: Unusual conditions, retries
  └─ ERROR: Failures, exceptions
```

## Configuration Management

```
config.py
  ├─ API Settings
  │  ├─ FASTAPI_HOST, PORT
  │  └─ MCP server PORTs
  │
  ├─ LLM Configuration
  │  ├─ ANTHROPIC_API_KEY
  │  └─ LLM_MODEL
  │
  ├─ Environment
  │  ├─ ENVIRONMENT (dev/prod)
  │  └─ DEBUG flag
  │
  └─ Business Rules
     ├─ Credit score thresholds
     ├─ DTI ratio limits
     ├─ Risk thresholds
     └─ Income requirements
```

## Deployment Topology

### Single Machine (Development)
```
localhost:8001  ← ApplicantDB MCP
localhost:8002  ← RiskRulesDB MCP
localhost:8003  ← DecisionSynthesis MCP
localhost:8004  ← NotificationSystem MCP
localhost:8000  ← FastAPI Microservice
localhost:8501  ← Streamlit UI
```

### Distributed (Production)
```
MCP Servers:
  server1:8001  ← ApplicantDB MCP
  server2:8002  ← RiskRulesDB MCP
  server3:8003  ← DecisionSynthesis MCP
  server4:8004  ← NotificationSystem MCP

Application:
  api1:8000     ← FastAPI Load Balancer
  api2:8000     ← FastAPI Instance 1
  api3:8000     ← FastAPI Instance 2

UI:
  ui1:8501      ← Streamlit UI
```

## Security Model

```
Input Validation
  └─ Pydantic models
     └─ Type checking, range validation

API Security
  └─ CORS enabled
  └─ Environment variables for secrets
  └─ No sensitive data in logs

Data Models
  └─ No hardcoded credentials
  └─ UUID-based case IDs
  └─ Audit trail for compliance

MCP Security
  └─ HTTP-based (no auth in MVP)
  └─ Localhost by default
  └─ Can add API key layer
```

## Performance Characteristics

| Operation | Time | Note |
|-----------|------|------|
| Profile Analysis | 100-200ms | MCP server call |
| Risk Analysis | 100-200ms | MCP server call |
| Decision Making | 50-100ms | Synthesis logic |
| Compliance | 50-100ms | Notification generation |
| Total (Parallel) | 400-600ms | Profile + Risk run in parallel |

## Scalability

### Horizontal Scaling
- Deploy multiple FastAPI instances behind load balancer
- Each instance gets unique orchestrator
- Agents can target MCP servers on different machines

### Vertical Scaling
- Increase asyncio worker threads
- Cache frequently used data
- Optimize MCP server performance

### Database Scaling (Future)
- Replace mock data with real database
- Add caching layer (Redis)
- Implement connection pooling

## Monitoring Points

```
Application Level
  ├─ /health endpoint (FastAPI)
  ├─ Processing time per application
  ├─ Error rate and error types
  └─ Decision distribution

Agent Level
  ├─ MCP server response times
  ├─ Agent success rate
  ├─ Timeout occurrences
  └─ Error details

System Level
  ├─ CPU usage
  ├─ Memory consumption
  ├─ Network I/O
  └─ Concurrent connections
```

## Extension Points

1. **New Agent**: Create agent class, connect to new MCP server
2. **New MCP Server**: Implement HTTP endpoints, register with agents
3. **New Decision Factor**: Add to risk scoring in DecisionSynthesis MCP
4. **New Business Rule**: Update config.py thresholds
5. **New UI Feature**: Add page to streamlit_app.py
6. **LLM Integration**: Use Claude for natural language explanations
