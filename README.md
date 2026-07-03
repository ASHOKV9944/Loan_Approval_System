# Multi-Agent Loan Approval System

A production-ready Multi-Agent Agentic AI system for automating loan application processing using FastAPI, Streamlit, LangGraph, and Claude AI.

## Features

✨ **Key Highlights:**
- 🤖 Multi-agent architecture with specialized domain experts
- 📡 MCP (Model Context Protocol) for standardized agent communication
- ⚡ Parallel processing for improved performance
- 📊 Explainable decisions with reasoning and factors
- 🔐 Compliance tracking with audit trail
- 🎯 Scalable microservices design
- 🎨 Interactive Streamlit UI

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set Environment Variables
```bash
cp .env.example .env
# Add your ANTHROPIC_API_KEY to .env
```

### 3. Start All Services
```bash
./start_services.sh
```

### 4. Access the UI
Open http://localhost:8501 in your browser

## System Architecture

### Layers

| Layer | Component | Technology |
|-------|-----------|-----------|
| **Presentation** | Chatbot UI | Streamlit |
| **Microservice** | REST API | FastAPI |
| **Orchestration** | Workflow Engine | LangGraph |
| **Agent** | Domain Experts | Custom Agents |
| **Communication** | Protocol | MCP Servers |

### Multi-Agent Workflow

```
┌─────────────────────────────────────────────────────────┐
│         Loan Application Submitted (Streamlit)          │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│     FastAPI Microservice (Validation & Routing)         │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│          LangGraph Orchestrator                         │
│  ┌───────────────────────────────────────────────────┐  │
│  │ Parallel Processing:                              │  │
│  │ ├─ Applicant Profile Agent (MCP: ApplicantDB)    │  │
│  │ └─ Financial Risk Agent (MCP: RiskRulesDB)       │  │
│  └───────────────────────────────────────────────────┘  │
│                     │                                    │
│  ┌───────────────────▼────────────────────────────────┐ │
│  │ Sequential Processing:                             │ │
│  │ ├─ Loan Decision Agent (MCP: DecisionSynthesis)   │ │
│  │ └─ Compliance Agent (MCP: NotificationSystem)     │ │
│  └───────────────────────────────────────────────────┘ │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
        ┌──────────────────────────┐
        │  Loan Decision Result    │
        │  ├─ Status               │
        │  ├─ Risk Score           │
        │  ├─ Decision Factors     │
        │  ├─ Case ID              │
        │  └─ Notifications        │
        └──────────────────────────┘
```

## Agents

### 1. Applicant Profile Agent 👤
Analyzes applicant demographics and financial stability:
- Income stability score
- Employment risk assessment
- Credit history review
- Application completeness check

### 2. Financial Risk Agent 💰
Evaluates financial metrics and risk indicators:
- Debt-to-income ratio calculation
- Credit score risk assessment
- Loan amount risk evaluation
- Anomaly detection

### 3. Loan Decision Agent 🎯
Makes final approval decision:
- Synthesizes all risk factors
- Calculates approval confidence
- Identifies key decision factors
- Recommends next actions

### 4. Compliance Agent ✅
Executes compliance and notifications:
- Generates case IDs
- Creates notification messages
- Logs decision for audit
- Triggers follow-up processes

## API Documentation

### Submit Loan Application
```bash
curl -X POST http://localhost:8000/apply-loan \
  -H "Content-Type: application/json" \
  -d '{
    "applicant_id": "APP001",
    "age": 35,
    "income": 60000,
    "employment_type": "Employed",
    "credit_score": 700,
    "loan_amount": 100000,
    "tenure_months": 60,
    "existing_liabilities": 5000,
    "location": "San Francisco, CA"
  }'
```

### Check Application Status
```bash
curl http://localhost:8000/application/APP-ABC12345
```

### Get System Statistics
```bash
curl http://localhost:8000/statistics
```

### Full API Documentation
Visit http://localhost:8000/docs

## Configuration

Key business rules in `src/config.py`:

```python
MIN_CREDIT_SCORE_APPROVED = 650        # Minimum credit score for approval
MAX_DTI_RATIO_APPROVED = 0.43          # Maximum debt-to-income ratio
MIN_INCOME = 15000                     # Minimum annual income
HIGH_RISK_THRESHOLD = 0.7              # High risk score threshold
MEDIUM_RISK_THRESHOLD = 0.4            # Medium risk score threshold
```

## Project Structure

```
Capestone_Ashok/
├── src/                           # Core application
│   ├── main.py                   # FastAPI microservice
│   ├── models.py                 # Data models
│   ├── config.py                 # Configuration
│   ├── logger.py                 # Logging
│   └── orchestrator.py           # LangGraph orchestrator
├── mcp_servers/                  # MCP Protocol servers
│   ├── applicant_mcp.py         # Applicant Profile MCP
│   ├── risk_mcp.py              # Risk Analysis MCP
│   ├── decision_mcp.py          # Decision Synthesis MCP
│   └── notification_mcp.py      # Notification MCP
├── agents/                       # Agent implementations
│   ├── applicant_agent.py       # Profile agent
│   ├── risk_agent.py            # Risk agent
│   ├── decision_agent.py        # Decision agent
│   └── compliance_agent.py      # Compliance agent
├── ui/                          # User interfaces
│   └── streamlit_app.py         # Streamlit chatbot UI
├── tests/                       # Unit tests
│   └── test_models.py          # Model tests
├── CLAUDE.md                    # Detailed documentation
├── README.md                    # This file
├── requirements.txt             # Python dependencies
├── .env.example                # Environment template
└── start_services.sh           # Service startup script
```

## Streamlit UI Features

### 📝 Submit Application Page
- Interactive form for loan application
- Real-time decision display
- Risk assessment visualization
- Decision explanation
- Key factors and recommendations

### 🔍 Check Status Page
- Retrieve previous applications by ID
- View detailed decision information
- Access full application data

### 📈 Dashboard Page
- Total applications processed
- Decision distribution (Approved/Rejected/Manual)
- Average risk score
- Processing time metrics

### ℹ️ System Info Page
- Architecture overview
- Agent responsibilities
- Technology stack
- Business rules reference

## Business Rules

### Decision Classification

| Score Range | Decision |
|------------|----------|
| ≥ 0.70 | APPROVED |
| 0.40 - 0.69 | MANUAL_REVIEW |
| < 0.40 | REJECTED |

### Risk Scoring

- **Profile Factors (0.4x)**: Income stability, employment type, age
- **Financial Factors (0.4x)**: DTI ratio, credit score, loan risk
- **Risk Factors (0.2x)**: Anomalies, debt burden, income adequacy

## Development

### Running Tests
```bash
pytest tests/ -v
```

### View API Documentation
http://localhost:8000/docs

### View Application Logs
```bash
tail -f logs/fastapi.log
tail -f logs/streamlit.log
tail -f logs/applicant_mcp.log
tail -f logs/risk_mcp.log
```

## Evaluation Criteria

✅ **Agentic AI Architecture Understanding**
- Specialized agents with single responsibilities
- Clear communication through MCP
- Independent agent operation
- Coordinated orchestration

✅ **LangGraph Orchestration**
- Async workflow execution
- Parallel processing where beneficial
- Sequential decision gates
- State management

✅ **MCP Protocol Usage**
- Standardized agent interfaces
- Clean separation of concerns
- Easy to extend with new agents
- Simple to modify behavior

✅ **Explainable Decisions**
- Decision factors listed
- Risk methodology transparent
- Confidence level provided
- Reasoning explained

✅ **Live Code Modification**
- Change business rules in config
- Update agent logic
- Modify MCP calculations
- Restart to apply changes

## Troubleshooting

### Issue: API Connection Refused
**Solution**: Ensure FastAPI server is running:
```bash
curl http://localhost:8000/health
```

### Issue: MCP Server Not Found
**Solution**: Check port availability and restart services:
```bash
lsof -i :8001,8002,8003,8004,8000
./start_services.sh
```

### Issue: ANTHROPIC_API_KEY Error
**Solution**: Add your API key to .env:
```bash
echo "ANTHROPIC_API_KEY=sk-..." >> .env
```

## Performance

- **Average Processing Time**: ~1-2 seconds
- **Parallel Execution**: Profile + Risk analysis run simultaneously
- **Throughput**: ~30-50 applications per minute per instance
- **Scalability**: Horizontal scaling via microservices replication

## Security Considerations

- API requests validated with Pydantic models
- No sensitive data in logs
- Case IDs generated with UUID
- Audit trail for compliance
- Environment variables for secrets

## Technology Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| UI | Streamlit | 1.28+ |
| API | FastAPI | 0.104+ |
| Orchestration | LangGraph | 0.0.20+ |
| MCP | FastAPI | 0.104+ |
| LLM | Anthropic Claude | Sonnet 4.6 |
| Language | Python | 3.8+ |

## Future Enhancements

- 🔄 LLM-based explanation generation
- 📊 Advanced ML scoring models
- 💾 Historical decision tracking
- 📱 Mobile app interface
- 🔗 Real database integration
- 🎯 A/B testing framework
- 🚨 Fraud detection agent
- 📈 Performance analytics dashboard

## License

MIT License - See LICENSE file for details

## Support

For issues, questions, or improvements:
1. Check CLAUDE.md for detailed documentation
2. Review API docs at http://localhost:8000/docs
3. Check logs in the `logs/` directory
4. Refer to individual agent implementations for logic

## Author

Capestone Project - Multi-Agent Agentic AI System
