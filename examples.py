"""
Example usage of the Loan Approval System API
Run this file to test the system with sample applications
"""
import requests
import json
from datetime import datetime
from typing import Dict, Any

# Configuration
BASE_URL = "http://localhost:8000"

def print_section(title: str):
    """Print a formatted section header"""
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70 + "\n")

def print_response(title: str, response: Dict[str, Any]):
    """Pretty print API response"""
    print(f"\n{title}:")
    print(json.dumps(response, indent=2, default=str))

def example_1_approved_applicant():
    """Example 1: Applicant likely to be approved"""
    print_section("Example 1: Well-Qualified Applicant (Likely Approval)")

    application = {
        "applicant_id": "APP001",
        "age": 35,
        "income": 120000,
        "employment_type": "Employed",
        "credit_score": 780,
        "loan_amount": 150000,
        "tenure_months": 84,
        "existing_liabilities": 20000,
        "location": "San Francisco, CA",
    }

    print("Application Data:")
    print(json.dumps(application, indent=2))

    try:
        response = requests.post(f"{BASE_URL}/apply-loan", json=application, timeout=30)
        response.raise_for_status()
        result = response.json()
        print_response("Decision Result", result)
        return result
    except requests.exceptions.RequestException as e:
        print(f"❌ Error: {e}")
        return None

def example_2_borderline_applicant():
    """Example 2: Borderline applicant requiring manual review"""
    print_section("Example 2: Borderline Applicant (Likely Manual Review)")

    application = {
        "applicant_id": "APP002",
        "age": 28,
        "income": 45000,
        "employment_type": "Self-Employed",
        "credit_score": 620,
        "loan_amount": 80000,
        "tenure_months": 60,
        "existing_liabilities": 15000,
        "location": "New York, NY",
    }

    print("Application Data:")
    print(json.dumps(application, indent=2))

    try:
        response = requests.post(f"{BASE_URL}/apply-loan", json=application, timeout=30)
        response.raise_for_status()
        result = response.json()
        print_response("Decision Result", result)
        return result
    except requests.exceptions.RequestException as e:
        print(f"❌ Error: {e}")
        return None

def example_3_high_risk_applicant():
    """Example 3: High-risk applicant likely to be rejected"""
    print_section("Example 3: High-Risk Applicant (Likely Rejection)")

    application = {
        "applicant_id": "APP003",
        "age": 45,
        "income": 35000,
        "employment_type": "Contract",
        "credit_score": 520,
        "loan_amount": 200000,
        "tenure_months": 60,
        "existing_liabilities": 50000,
        "location": "Chicago, IL",
    }

    print("Application Data:")
    print(json.dumps(application, indent=2))

    try:
        response = requests.post(f"{BASE_URL}/apply-loan", json=application, timeout=30)
        response.raise_for_status()
        result = response.json()
        print_response("Decision Result", result)
        return result
    except requests.exceptions.RequestException as e:
        print(f"❌ Error: {e}")
        return None

def example_4_get_statistics():
    """Example 4: Get system statistics"""
    print_section("Example 4: System Statistics")

    try:
        response = requests.get(f"{BASE_URL}/statistics", timeout=10)
        response.raise_for_status()
        result = response.json()
        print_response("Statistics", result)
        return result
    except requests.exceptions.RequestException as e:
        print(f"❌ Error: {e}")
        return None

def example_5_check_application(app_id: str):
    """Example 5: Check status of a specific application"""
    print_section(f"Example 5: Check Application Status ({app_id})")

    try:
        response = requests.get(f"{BASE_URL}/application/{app_id}", timeout=10)
        response.raise_for_status()
        result = response.json()
        print_response("Application Details", result)
        return result
    except requests.exceptions.RequestException as e:
        print(f"❌ Error: {e}")
        return None

def example_6_health_check():
    """Example 6: Health check"""
    print_section("Example 6: System Health Check")

    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        response.raise_for_status()
        result = response.json()
        print_response("Health Status", result)
        return result
    except requests.exceptions.RequestException as e:
        print(f"❌ Error: {e}")
        return None

def main():
    """Run all examples"""
    print("\n" + "╔" + "="*68 + "╗")
    print("║  Multi-Agent Loan Approval System - API Examples" + " "*20 + "║")
    print("╚" + "="*68 + "╝\n")

    print("ℹ️  Make sure all services are running:")
    print("   ./start_services.sh")
    print("\nℹ️  API Documentation available at:")
    print("   http://localhost:8000/docs\n")

    # First, check if API is running
    print("🔍 Checking API connectivity...")
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            print("✅ API is running!\n")
        else:
            print(f"❌ API returned status {response.status_code}")
            return
    except requests.exceptions.RequestException as e:
        print(f"❌ Cannot connect to API: {e}")
        print("\nMake sure the FastAPI server is running:")
        print("  python -m src.main")
        return

    # Run examples
    app_ids = []

    # Example 1
    result1 = example_1_approved_applicant()
    if result1:
        app_ids.append(result1["application_id"])

    # Example 2
    result2 = example_2_borderline_applicant()
    if result2:
        app_ids.append(result2["application_id"])

    # Example 3
    result3 = example_3_high_risk_applicant()
    if result3:
        app_ids.append(result3["application_id"])

    # Example 4
    example_4_get_statistics()

    # Example 5 - Check first application
    if app_ids:
        example_5_check_application(app_ids[0])

    # Example 6
    example_6_health_check()

    # Summary
    print_section("Summary")
    print("✅ Examples completed!")
    print(f"📝 Submitted {len(app_ids)} applications:")
    for i, app_id in enumerate(app_ids, 1):
        print(f"   {i}. {app_id}")
    print("\nℹ️  Applications are stored in memory. View them with:")
    print("   GET /applications")
    print("   GET /application/{application_id}")

if __name__ == "__main__":
    main()
