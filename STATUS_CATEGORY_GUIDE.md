# Status Category Feature - User Guide

## Overview
The Loan Approval System now includes a comprehensive **Status Category** feature that displays the status of previously submitted loan applications with detailed categorization and visual indicators.

## Accessing Previous Applications

### Method 1: Search by Application ID
1. Go to http://localhost:8501
2. Click **"Check Status"** in the left sidebar
3. Select the **"Search by ID"** tab
4. Enter the Application ID (e.g., `APP-8FC9A5A0`)
5. Click **"Check Status"** button
6. View the detailed application information

### Method 2: View All Applications
1. Go to http://localhost:8501
2. Click **"Check Status"** in the left sidebar
3. Select the **"View All Applications"** tab
4. Click **"Refresh Applications List"**
5. See a table of all submitted applications

## Status Categories

### Status Category Types

| Status | Icon | Meaning |
|--------|------|---------|
| **APPROVED** | ✅ | Application approved, loan can proceed |
| **REJECTED** | ❌ | Application rejected, does not meet criteria |
| **MANUAL_REVIEW** | ⏳ | Requires human review for final decision |

## Information Displayed

### Search by ID View

When you search for a specific application, you'll see:

#### 1. Status Category Section
- **Status Category**: The approval decision (APPROVED/REJECTED/MANUAL_REVIEW)
- **Risk Level**: Visual indicator (🟢 Low / 🟡 Medium / 🔴 High Risk)
- **Risk Score**: Numeric risk value (0-1)
- **Confidence Level**: Decision confidence percentage

#### 2. Case Information
- **Case ID**: Unique identifier for tracking
- **Application ID**: Original application reference
- **Submitted**: Date and time of submission

#### 3. Decision Explanation
- Text explanation of why the decision was made
- Reasoning based on applicant profile and financial analysis

#### 4. Key Decision Factors
- Numbered list of factors that influenced the decision
- Examples:
  - Good credit score
  - Strong income stability
  - Low employment risk
  - High debt-to-income ratio

#### 5. Financial Analysis
- **DTI Ratio**: Debt-to-Income percentage
- **Credit Risk Level**: Low/Medium/High/Very High
- **Loan Amount Risk**: Assessment of loan amount risk

#### 6. Applicant Profile
- **Income Stability**: Percentage based on employment type
- **Employment Risk**: Low/Medium/High assessment
- **Application Completeness**: Percentage of form completion

#### 7. Compliance Action
- **Action Taken**: What compliance actions were executed
- **Notification Sent**: Whether the applicant was notified

### View All Applications View

A table showing all applications with columns:
- **Application ID**: Link to details
- **Status**: Approval decision (with emoji)
- **Risk Score**: Numeric risk value
- **Risk Level**: Visual risk category
- **Case ID**: Tracking ID
- **Submitted**: Application date

#### Summary Statistics
Below the table:
- **Total**: Total applications processed
- **✅ Approved**: Count of approved applications
- **❌ Rejected**: Count of rejected applications
- **⏳ Manual Review**: Count requiring manual review

## Risk Level Indicators

### Visual Risk Levels
- 🟢 **Low Risk**: Score < 0.3 (Generally safe)
- 🟡 **Medium Risk**: Score 0.3-0.6 (Moderate concern)
- 🔴 **High Risk**: Score > 0.6 (High concern)

### What Affects Risk Score
- Credit score
- Debt-to-income ratio
- Employment type and stability
- Loan amount relative to income
- Existing liabilities
- Income level

## Decision Thresholds

Applications are automatically categorized based on:

| Score | Decision |
|-------|----------|
| ≥ 0.70 | ✅ APPROVED |
| 0.40 - 0.69 | ⏳ MANUAL_REVIEW |
| < 0.40 | ❌ REJECTED |

## Example Applications

### Example 1: Approved Application
```
ID: APP-8FC9A5A0
Status: ✅ APPROVED
Risk Score: 0.346
Risk Level: 🟡 Medium Risk
Key Factors:
  1. Good credit score
  2. Strong income stability
  3. Low employment risk
```

### Example 2: Rejected Application
```
ID: APP-0F1E96E5
Status: ❌ REJECTED
Risk Score: 0.955
Risk Level: 🔴 High Risk
Key Factors:
  1. Poor credit score
  2. High debt-to-income ratio
  3. Excessive liabilities
```

## FAQs

### Q: How can I find my application status?
**A**: Use the "Search by ID" tab in the "Check Status" page and enter your Application ID.

### Q: What does the risk score mean?
**A**: It's a 0-1 scale where 0 = lowest risk and 1 = highest risk. Scores are based on multiple financial factors.

### Q: Can I see all my applications at once?
**A**: Yes! Use the "View All Applications" tab to see a table of all submitted applications.

### Q: What does "Manual Review" mean?
**A**: The application has mixed signals (moderate risk) and requires human review for final approval.

### Q: How is the Status Category determined?
**A**: Based on the overall risk score, approval confidence, and multiple financial factors evaluated by the AI agents.

## Technical Details

### Available Application IDs
To find previous application IDs:
1. Go to "View All Applications" tab
2. Refresh the list
3. Copy any Application ID from the table

### API Endpoints
- `GET /application/{application_id}` - Get single application details
- `GET /applications?limit=100&offset=0` - List all applications with pagination

## Tips

✅ **DO:**
- Use Application IDs to track specific applications
- Review the key decision factors to understand decisions
- Check risk levels to gauge approval likelihood
- Use the summary statistics to track approval trends

❌ **DON'T:**
- Resubmit applications immediately if rejected
- Ignore warnings about high DTI ratios
- Overlook the key decision factors section
- Miss the confidence level indicator

## Support

For more details:
- Check CLAUDE.md for system architecture
- Review QUICKSTART.md for API usage
- Visit http://localhost:8000/docs for API documentation
