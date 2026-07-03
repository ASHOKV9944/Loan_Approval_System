#!/bin/bash
# Start all services for the Loan Approval System

set -e

echo "🚀 Starting Loan Approval System Services..."
echo ""

# Load environment variables
if [ -f .env ]; then
    export $(cat .env | grep -v '#' | xargs)
else
    echo "⚠️  .env file not found. Using defaults."
fi

# Create logs directory
mkdir -p logs

# Function to kill processes on exit
cleanup() {
    echo ""
    echo "⏹️  Shutting down services..."
    pkill -f "python.*mcp_servers" 2>/dev/null || true
    pkill -f "python.*src/main.py" 2>/dev/null || true
    pkill -f "streamlit run" 2>/dev/null || true
    wait
    echo "✅ All services stopped."
}

trap cleanup EXIT

# Start MCP Servers
echo "📡 Starting MCP Servers..."
echo ""

echo "  1️⃣  ApplicantDB MCP Server (port 8001)..."
python -m mcp_servers.applicant_mcp > logs/applicant_mcp.log 2>&1 &
APPLICANT_PID=$!
sleep 1

echo "  2️⃣  RiskRulesDB MCP Server (port 8002)..."
python -m mcp_servers.risk_mcp > logs/risk_mcp.log 2>&1 &
RISK_PID=$!
sleep 1

echo "  3️⃣  DecisionSynthesis MCP Server (port 8003)..."
python -m mcp_servers.decision_mcp > logs/decision_mcp.log 2>&1 &
DECISION_PID=$!
sleep 1

echo "  4️⃣  NotificationSystem MCP Server (port 8004)..."
python -m mcp_servers.notification_mcp > logs/notification_mcp.log 2>&1 &
NOTIFICATION_PID=$!
sleep 1

echo "✅ MCP Servers started"
echo ""

# Start FastAPI Microservice
echo "🌐 Starting FastAPI Microservice..."
python -m src.main > logs/fastapi.log 2>&1 &
FASTAPI_PID=$!
sleep 2

echo "✅ FastAPI Microservice started (http://localhost:8000)"
echo ""

# Start Streamlit UI
echo "🎨 Starting Streamlit UI..."
streamlit run ui/streamlit_app.py --server.port=8501 --logger.level=warning > logs/streamlit.log 2>&1 &
STREAMLIT_PID=$!
sleep 2

echo "✅ Streamlit UI started (http://localhost:8501)"
echo ""

# Display URLs
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🎯 Services Running:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "  UI                    http://localhost:8501"
echo "  FastAPI               http://localhost:8000"
echo "  API Docs              http://localhost:8000/docs"
echo ""
echo "  ApplicantDB MCP       http://localhost:8001"
echo "  RiskRulesDB MCP       http://localhost:8002"
echo "  DecisionSynthesis MCP http://localhost:8003"
echo "  NotificationSystem MCP http://localhost:8004"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "📝 View logs:"
echo "  tail -f logs/fastapi.log"
echo "  tail -f logs/streamlit.log"
echo "  tail -f logs/applicant_mcp.log"
echo ""
echo "Press Ctrl+C to stop all services..."
echo ""

# Wait for all processes
wait
