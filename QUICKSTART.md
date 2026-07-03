# Quick Start Guide - Loan Approval System

## 🚀 Get Running in 5 Minutes

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Set API Key
```bash
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
# For testing, you can use a placeholder and test without LLM features
```

### Step 3: Start Services
```bash
./start_services.sh
```

You'll see output like:
```
🚀 Starting Loan Approval System Services...
📡 Starting MCP Servers...
  1️⃣  ApplicantDB MCP Server (port 8001)...
  2️⃣  RiskRulesDB MCP Server (port 8002)...
  3️⃣  DecisionSynthesis MCP Server (port 8003)...
  4️⃣  NotificationSystem MCP Server (port 8004)...
✅ MCP Servers started

🌐 Starting FastAPI Microservice...
✅ FastAPI Microservice started (http://localhost:8000)

🎨 Starting Streamlit UI...
✅ Streamlit UI started (http://localhost:8501)
```

### Step 4: Access the System

Open your browser:
- **UI**: http://localhost:8501 (Streamlit chatbot)
- **API Docs**: http://localhost:8000/docs (Swagger documentation)
- **Health**: http://localhost:8000/health

## 📝 Submit Your First Application

### Via Streamlit UI (Easiest)
1. Go to http://localhost:8501
2. Click "Submit Application" tab
3. Fill in the form:
   - Applicant ID: APP001
   - Age: 35
   - Income: $60,000
   - Employment: Employed
   - Credit Score: 700
   - Loan Amount: $100,000
   - Tenure: 60 months
   - Liabilities: $5,000
   - Location: San Francisco, CA
4. Click "Submit Application"
5. See instant decision!

### Via API (For Testing)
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

### Via Python Script
```bash
python examples.py
```

This runs 3 example applications and shows how decisions vary.

## 📊 Understanding the Decision

Each application receives:

1. **Status Badge**
   - ✅ APPROVED: Application meets criteria
   - ❌ REJECTED: Too risky
   - ⏳ MANUAL_REVIEW: Need human review

2. **Risk Score** (0-1)
   - 🟢 < 0.3: Low risk
   - 🟡 0.3-0.6: Medium risk
   - 🔴 > 0.6: High risk

3. **Key Factors**
   - Income stability
   - Credit score assessment
   - Debt-to-income ratio
   - Employment type
   - Loan amount risk

4. **Case ID**
   - Unique ID for tracking
   - Format: CASE-YYYYMMDD-XXXXXXXX

## 🔍 Check Application Status

### Via UI
- Go to "Check Status" tab
- Enter Application ID (e.g., APP-ABC12345)
- View full decision details

### Via API
```bash
curl http://localhost:8000/application/APP-ABC12345
```

## 📈 View Dashboard

Go to http://localhost:8501 → "Dashboard" tab to see:
- Total applications processed
- Approval statistics
- Average risk score
- Average processing time

## 🏗️ System Architecture Overview

```
Streamlit UI (Port 8501)
    ↓
FastAPI (Port 8000)
    ↓
LangGraph Orchestrator
    ├→ Applicant Profile Agent → ApplicantDB MCP (8001)
    ├→ Financial Risk Agent → RiskRulesDB MCP (8002)
    ├→ Decision Agent → DecisionSynthesis MCP (8003)
    └→ Compliance Agent → NotificationSystem MCP (8004)
    ↓
Result to UI
```

## 🎯 Test Cases

### Test 1: Approved Applicant
```json
{
  "applicant_id": "APP001",
  "age": 35,
  "income": 120000,
  "employment_type": "Employed",
  "credit_score": 780,
  "loan_amount": 150000,
  "tenure_months": 84,
  "existing_liabilities": 20000,
  "location": "San Francisco, CA"
}
```
**Expected**: ✅ APPROVED

### Test 2: Manual Review
```json
{
  "applicant_id": "APP002",
  "age": 28,
  "income": 45000,
  "employment_type": "Self-Employed",
  "credit_score": 620,
  "loan_amount": 80000,
  "tenure_months": 60,
  "existing_liabilities": 15000,
  "location": "New York, NY"
}
```
**Expected**: ⏳ MANUAL_REVIEW

### Test 3: Rejected Applicant
```json
{
  "applicant_id": "APP003",
  "age": 45,
  "income": 35000,
  "employment_type": "Contract",
  "credit_score": 520,
  "loan_amount": 200000,
  "tenure_months": 60,
  "existing_liabilities": 50000,
  "location": "Chicago, IL"
}
```
**Expected**: ❌ REJECTED

## 🛠️ Viewing Logs

In separate terminals:

```bash
# FastAPI logs
tail -f logs/fastapi.log

# Streamlit logs
tail -f logs/streamlit.log

# MCP server logs
tail -f logs/applicant_mcp.log
tail -f logs/risk_mcp.log
tail -f logs/decision_mcp.log
tail -f logs/notification_mcp.log
```

## 🔧 Stop Services

Press `Ctrl+C` in the terminal where `start_services.sh` is running.

Services will shut down gracefully:
```
⏹️  Shutting down services...
✅ All services stopped.
```

## 📚 Documentation

- **CLAUDE.md**: Detailed technical documentation
- **README.md**: Project overview and features
- **ARCHITECTURE.md**: System design and data flow
- **examples.py**: Example usage patterns
- **API Docs**: http://localhost:8000/docs (Swagger UI)

## 🐛 Troubleshooting

### "Cannot connect to API"
```bash
# Check if FastAPI is running
curl http://localhost:8000/health

# Check if port is in use
lsof -i :8000
```

### "MCP Server not found"
```bash
# Check all ports are available
lsof -i :8001,8002,8003,8004,8000

# Restart services
./start_services.sh
```

### "ModuleNotFoundError"
```bash
# Ensure dependencies are installed
pip install -r requirements.txt

# Check Python version (3.8+)
python --version
```

## 💡 Try These

### 1. Run Example Applications
```bash
python examples.py
```
Submits 3 different applicant profiles and shows results.

### 2. Check API Documentation
http://localhost:8000/docs
Interactive Swagger UI for all endpoints.

### 3. View System Info
http://localhost:8501 → "System Info" tab
Architecture overview and business rules.

### 4. Test Different Decision Paths
Try the 3 test cases above in the UI to see different decision outcomes.

## 🎓 Learning Path

1. **Understand the UI**: Try submitting applications in Streamlit
2. **Explore the API**: Use Swagger at /docs
3. **Read the Code**:
   - Start with `src/orchestrator.py` (workflow)
   - Check `agents/` folder (agent logic)
   - Review `mcp_servers/` (business logic)
4. **Run Examples**: Execute `examples.py`
5. **Modify and Test**: Change business rules in `src/config.py`

## 🚀 Next Steps

- Deploy to production with Docker
- Add real database backend
- Integrate with actual credit scoring APIs
- Implement LLM-based explanations
- Add more agents (fraud detection, etc.)
- Build admin dashboard

---

**Questions?** Check CLAUDE.md or review the code comments!
