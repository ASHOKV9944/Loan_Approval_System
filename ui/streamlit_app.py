"""
Streamlit Chatbot UI for Loan Application System
Provides user interface for submitting loan applications and viewing decisions
"""
import streamlit as st
import requests
import json
from datetime import datetime
from typing import Dict, Any, Optional
import pandas as pd

# Configuration
API_BASE_URL = "http://localhost:8000"

# Page styling
st.set_page_config(
    page_title="Loan Approval System",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
    <style>
    .main {
        padding: 0rem 0rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    </style>
    """, unsafe_allow_html=True)

def check_api_health() -> bool:
    """Check if API is running"""
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=2)
        return response.status_code == 200
    except Exception:
        return False

def submit_loan_application(application_data: Dict[str, Any]) -> Optional[Dict]:
    """Submit loan application to API"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/apply-loan",
            json=application_data,
            timeout=30,
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        st.error(f"Error submitting application: {e}")
        return None

def get_application(app_id: str) -> Optional[Dict]:
    """Retrieve an application by ID"""
    try:
        response = requests.get(
            f"{API_BASE_URL}/application/{app_id}",
            timeout=10,
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        st.error(f"Error retrieving application: {e}")
        return None

def get_statistics() -> Optional[Dict]:
    """Get system statistics"""
    try:
        response = requests.get(f"{API_BASE_URL}/statistics", timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        st.warning(f"Could not fetch statistics: {e}")
        return None

def get_all_applications(limit: int = 100, offset: int = 0) -> Optional[Dict]:
    """Get all applications"""
    try:
        response = requests.get(
            f"{API_BASE_URL}/applications",
            params={"limit": limit, "offset": offset},
            timeout=10,
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        st.warning(f"Could not fetch applications: {e}")
        return None

def display_decision_badge(status: str) -> str:
    """Display decision status with emoji"""
    badges = {
        "APPROVED": "✅ APPROVED",
        "REJECTED": "❌ REJECTED",
        "MANUAL_REVIEW": "⏳ MANUAL REVIEW",
        "PROCESSING": "⏳ PROCESSING",
    }
    return badges.get(status, status)

def display_risk_level(score: float) -> str:
    """Display risk level with color"""
    if score < 0.3:
        return "🟢 Low Risk"
    elif score < 0.6:
        return "🟡 Medium Risk"
    else:
        return "🔴 High Risk"

# Main app
st.title("🏦 Multi-Agent Loan Approval System")
st.markdown("---")

# Check API status
if not check_api_health():
    st.error("❌ API is not running. Please start the FastAPI server first.")
    st.stop()

st.success("✅ API is running and ready!")

# Sidebar navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Select Page",
    ["Submit Application", "Check Status", "Dashboard", "System Info"],
    help="Navigate between different pages of the Loan Approval System"
)

# Page: Submit Application
if page == "Submit Application":
    st.header("📝 Submit Loan Application")

    with st.form("loan_application_form"):
        col1, col2 = st.columns(2)

        with col1:
            applicant_id = st.text_input(
                "Applicant ID",
                value="APP001",
                help="Unique identifier for the applicant"
            )
            age = st.slider("Age", 18, 100, 35)
            income = st.number_input(
                "Annual Income ($)",
                value=60000,
                min_value=15000,
                step=5000,
            )
            employment_type = st.selectbox(
                "Employment Type",
                ["Employed", "Self-Employed", "Retired", "Contract", "Unemployed"],
            )

        with col2:
            credit_score = st.slider("Credit Score", 300, 850, 700)
            loan_amount = st.number_input(
                "Loan Amount ($)",
                value=100000,
                min_value=1000,
                step=5000,
            )
            tenure_months = st.slider(
                "Loan Tenure (months)",
                6,
                360,
                60,
                step=6,
            )
            existing_liabilities = st.number_input(
                "Existing Liabilities ($)",
                value=0,
                min_value=0,
                step=1000,
            )

        location = st.text_input("Location", value="San Francisco, CA")

        submitted = st.form_submit_button("Submit Application", use_container_width=True)

        if submitted:
            with st.spinner("Processing application..."):
                application_data = {
                    "applicant_id": applicant_id,
                    "age": age,
                    "income": income,
                    "employment_type": employment_type,
                    "credit_score": credit_score,
                    "loan_amount": loan_amount,
                    "tenure_months": tenure_months,
                    "existing_liabilities": existing_liabilities,
                    "location": location,
                }

                result = submit_loan_application(application_data)

                if result:
                    st.session_state.last_app_id = result["application_id"]

                    st.success(f"✅ Application submitted successfully!")
                    st.markdown("---")

                    # Display decision
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric(
                            "Decision",
                            display_decision_badge(result["status"]),
                        )
                    with col2:
                        st.metric(
                            "Risk Level",
                            display_risk_level(result["decision"]["risk_score"]),
                        )
                    with col3:
                        st.metric(
                            "Processing Time",
                            f"{result['processing_time_ms']:.0f} ms",
                        )

                    st.markdown("---")
                    st.subheader("📊 Decision Details")

                    decision_col1, decision_col2 = st.columns(2)
                    with decision_col1:
                        st.write("**Risk Score**", f"{result['decision']['risk_score']:.3f}")
                        st.write("**Confidence**", f"{result['decision']['confidence_level']:.1%}")

                    with decision_col2:
                        st.write("**Case ID**", result["compliance_action"]["case_id"])
                        st.write("**Application ID**", result["application_id"])

                    st.subheader("📝 Explanation")
                    st.info(result["decision"]["explanation"])

                    st.subheader("🎯 Key Decision Factors")
                    for i, factor in enumerate(result["decision"]["key_decision_factors"], 1):
                        st.write(f"{i}. {factor}")

                    st.subheader("💼 Financial Analysis")
                    fin_col1, fin_col2, fin_col3 = st.columns(3)
                    with fin_col1:
                        st.metric("DTI Ratio", f"{result['financial_analysis']['debt_to_income_ratio']:.2%}")
                    with fin_col2:
                        st.metric("Credit Risk Level", result["financial_analysis"]["credit_score_risk_level"])
                    with fin_col3:
                        st.metric("Loan Amount Risk", result["financial_analysis"]["loan_amount_risk"])

                    st.subheader("👤 Applicant Profile")
                    profile_col1, profile_col2, profile_col3 = st.columns(3)
                    with profile_col1:
                        st.metric("Income Stability", f"{result['applicant_profile']['income_stability_score']:.2%}")
                    with profile_col2:
                        st.metric("Employment Risk", result["applicant_profile"]["employment_risk"])
                    with profile_col3:
                        st.metric("Completeness", f"{result['applicant_profile']['application_completeness']:.0%}")

                    # Store in session state for quick access
                    st.session_state.last_result = result

# Page: Check Status
elif page == "Check Status":
    st.header("🔍 Check Application Status")

    tab1, tab2 = st.tabs(["Search by ID", "View All Applications"])

    with tab1:
        st.subheader("Search Single Application")
        app_id = st.text_input("Enter Application ID", placeholder="e.g., APP-8FC9A5A0")

        if st.button("Check Status", use_container_width=True):
            if not app_id:
                st.warning("Please enter an Application ID")
            else:
                with st.spinner("Retrieving application..."):
                    result = get_application(app_id)

                    if result:
                        st.success(f"✅ Application found!")
                        st.markdown("---")

                        # Status Category Section
                        col1, col2, col3, col4 = st.columns(4)
                        with col1:
                            st.metric(
                                "Status Category",
                                display_decision_badge(result["status"]),
                            )
                        with col2:
                            st.metric("Risk Level", display_risk_level(result['decision']['risk_score']))
                        with col3:
                            st.metric("Risk Score", f"{result['decision']['risk_score']:.3f}")
                        with col4:
                            st.metric("Confidence", f"{result['decision']['confidence_level']:.1%}")

                        st.markdown("---")

                        # Case Information
                        st.subheader("📋 Case Information")
                        case_col1, case_col2, case_col3 = st.columns(3)
                        with case_col1:
                            st.write("**Case ID**", result["compliance_action"]["case_id"])
                        with case_col2:
                            st.write("**Application ID**", result["application_id"])
                        with case_col3:
                            st.write("**Submitted**", result["created_at"])

                        st.markdown("---")

                        # Decision Explanation
                        st.subheader("📝 Decision Explanation")
                        st.info(result["decision"]["explanation"])

                        st.subheader("🎯 Key Decision Factors")
                        for i, factor in enumerate(result["decision"]["key_decision_factors"], 1):
                            st.write(f"{i}. {factor}")

                        st.markdown("---")

                        # Financial Analysis
                        st.subheader("💼 Financial Analysis")
                        fin_col1, fin_col2, fin_col3 = st.columns(3)
                        with fin_col1:
                            st.metric("DTI Ratio", f"{result['financial_analysis']['debt_to_income_ratio']:.2%}")
                        with fin_col2:
                            st.metric("Credit Risk Level", result["financial_analysis"]["credit_score_risk_level"])
                        with fin_col3:
                            st.metric("Loan Amount Risk", result["financial_analysis"]["loan_amount_risk"])

                        st.markdown("---")

                        # Applicant Profile
                        st.subheader("👤 Applicant Profile")
                        profile_col1, profile_col2, profile_col3 = st.columns(3)
                        with profile_col1:
                            st.metric("Income Stability", f"{result['applicant_profile']['income_stability_score']:.2%}")
                        with profile_col2:
                            st.metric("Employment Risk", result["applicant_profile"]["employment_risk"])
                        with profile_col3:
                            st.metric("Completeness", f"{result['applicant_profile']['application_completeness']:.0%}")

                        st.markdown("---")

                        # Compliance Action
                        st.subheader("✅ Compliance Action")
                        compliance_col1, compliance_col2 = st.columns(2)
                        with compliance_col1:
                            st.write("**Action Taken**", result["compliance_action"]["action_taken"])
                        with compliance_col2:
                            st.write("**Notification Sent**", "✅ Yes" if result["compliance_action"]["notification_sent"] else "❌ No")

                        with st.expander("View Full Application JSON"):
                            st.json(result)

    with tab2:
        st.subheader("All Applications")

        if st.button("Refresh Applications List", use_container_width=True):
            with st.spinner("Loading applications..."):
                apps_data = get_all_applications(limit=100)

                if apps_data and ("items" in apps_data or "applications" in apps_data):
                    applications = apps_data.get("items", apps_data.get("applications", []))

                    if len(applications) == 0:
                        st.info("No applications submitted yet.")
                    else:
                        st.success(f"✅ Found {len(applications)} application(s)")

                        # Create a formatted dataframe
                        app_list = []
                        for app in applications:
                            status = app.get("status", "UNKNOWN")
                            risk_score = app.get("decision", {}).get("risk_score", 0)
                            app_list.append({
                                "Application ID": app.get("application_id", "N/A"),
                                "Status": display_decision_badge(status),
                                "Risk Score": f"{risk_score:.3f}",
                                "Risk Level": display_risk_level(risk_score),
                                "Case ID": app.get("compliance_action", {}).get("case_id", "N/A"),
                                "Submitted": app.get("created_at", "N/A").split("T")[0],
                            })

                        df = pd.DataFrame(app_list)

                        # Display table
                        st.dataframe(df, use_container_width=True, hide_index=True)

                        # Summary Statistics
                        st.markdown("---")
                        st.subheader("📊 Status Summary")

                        status_counts = {}
                        for app in applications:
                            status = app.get("status", "UNKNOWN")
                            status_counts[status] = status_counts.get(status, 0) + 1

                        stat_col1, stat_col2, stat_col3, stat_col4 = st.columns(4)
                        with stat_col1:
                            st.metric("Total", len(applications))
                        with stat_col2:
                            st.metric("✅ Approved", status_counts.get("APPROVED", 0))
                        with stat_col3:
                            st.metric("❌ Rejected", status_counts.get("REJECTED", 0))
                        with stat_col4:
                            st.metric("⏳ Manual Review", status_counts.get("MANUAL_REVIEW", 0))
                else:
                    st.warning("Could not load applications")

# Page: Dashboard
elif page == "Dashboard":
    st.header("📈 System Dashboard")

    stats = get_statistics()

    if stats:
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Applications", stats["total_applications"])
        with col2:
            approved = stats["by_status"].get("APPROVED", 0)
            st.metric("Approved", approved)
        with col3:
            rejected = stats["by_status"].get("REJECTED", 0)
            st.metric("Rejected", rejected)
        with col4:
            manual = stats["by_status"].get("MANUAL_REVIEW", 0)
            st.metric("Manual Review", manual)

        st.markdown("---")

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Avg Risk Score", f"{stats['average_risk_score']:.3f}")
        with col2:
            st.metric("Avg Processing Time", f"{stats['average_processing_time_ms']:.0f} ms")

        st.markdown("---")

        if stats["total_applications"] > 0:
            approval_rate = (approved / stats["total_applications"]) * 100
            st.subheader("📊 Decision Distribution")

            status_data = stats["by_status"]
            st.bar_chart(status_data)

    else:
        st.info("No statistics available yet.")

# Page: System Info
elif page == "System Info":
    st.header("ℹ️ System Information")

    st.subheader("🏛️ Architecture Overview")
    st.write("""
    **Multi-Agent Agentic AI System Architecture:**

    1. **Presentation Layer**: Streamlit UI (this page)
    2. **Microservice Layer**: FastAPI REST endpoints
    3. **Orchestration Layer**: LangGraph workflow engine
    4. **Agent Layer**: Domain-specific agents via MCP
    5. **Communication Layer**: MCP protocol servers

    **Key Features:**
    - Parallel agent execution for profile and risk analysis
    - Rule-based decision synthesis
    - Compliance and notification handling
    - Explainable AI outputs
    """)

    st.subheader("🤖 Agent Responsibilities")
    agents = {
        "Applicant Profile Agent": "Analyzes income stability, employment risk, and credit history",
        "Financial Risk Agent": "Evaluates DTI ratio, credit risk, loan risk, and anomalies",
        "Loan Decision Agent": "Synthesizes decision based on multiple risk factors",
        "Compliance Agent": "Executes compliance actions and sends notifications",
    }

    for agent, responsibility in agents.items():
        st.write(f"**{agent}**: {responsibility}")

    st.subheader("🔧 Technology Stack")
    tech_stack = {
        "UI": "Streamlit",
        "API": "FastAPI",
        "Orchestration": "LangGraph",
        "Communication": "MCP (Model Context Protocol)",
        "LLM": "Claude Sonnet 4.6",
        "Language": "Python",
    }

    for tech, tool in tech_stack.items():
        st.write(f"**{tech}**: {tool}")

    st.subheader("📝 Business Rules")
    st.write("""
    - **Minimum Credit Score for Approval**: 650
    - **Maximum DTI Ratio for Approval**: 43%
    - **Minimum Annual Income**: $15,000
    - **High Risk Threshold**: 0.70
    - **Medium Risk Threshold**: 0.40
    """)

if __name__ == "__main__":
    pass
