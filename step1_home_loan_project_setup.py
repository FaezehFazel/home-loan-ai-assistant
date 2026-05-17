from pathlib import Path

PROJECT_NAME = "agentic_ai_home_loan_assistant"

folders = [
    "data",
    "documents/policies",
    "documents/procedures",
    "src",
    "evals",
    "logs",
]

files = {
    "README.md": """# Agentic AI Home Loan Application Assistant

This project is a home-based prototype of an enterprise-style AI agent for banking lending operations.

The system will use:
- Synthetic home loan application data
- Synthetic customer financial profiles
- Lending policy documents
- RAG retrieval
- Tool calling
- Agent orchestration
- Responsible AI guardrails
- Audit logging
- Evaluation tests

## Use Case

A lending analyst asks:

> Review application APP-001 and summarise whether it is ready for credit assessment.

The AI agent should:
1. Retrieve application data
2. Retrieve applicant financial profile
3. Search lending policy documents
4. Calculate basic lending indicators
5. Identify missing information
6. Recommend next action
7. Provide evidence
8. Log the review
""",

    "project_definition.md": """# Project Definition

## Project Name
Agentic AI Home Loan Application Assistant

## Business Problem
Lending teams review many home loan applications manually. The process involves checking income, expenses, liabilities, deposit, property value, and policy requirements. The goal is to help analysts prepare applications faster and more consistently before formal credit assessment.

## Target User
Internal lending analysts, credit operations teams, and AI/product teams building internal banking tools.

## Main User Question
Review application APP-001 and summarise whether it is ready for credit assessment.

## Scope
This prototype uses synthetic data only.

## Included
- Home loan application review
- Customer income and liability lookup
- Loan-to-value ratio calculation
- Debt-to-income ratio calculation
- Policy document retrieval
- Missing document detection
- Explainable summary
- Audit logging
- Responsible AI guardrails

## Excluded
- Real customer data
- Real Bank systems
- Automated lending approval
- Credit decision automation
- Customer-facing financial advice

## Success Criteria
The system should:
- Use application data correctly
- Retrieve relevant lending policy sections
- Calculate simple lending indicators
- Identify missing documents
- Explain its recommendation
- Avoid unsupported claims
- Flag cases requiring human credit review
- Log the review for auditability
""",

    "documents/policies/lending_policy.md": """# Home Loan Lending Policy

## Purpose
This policy defines key checks required before a home loan application is ready for credit assessment.

## Application Readiness Criteria
An application may be considered ready for credit assessment when:

1. Applicant identity information is complete.
2. Income documents are provided.
3. Employment details are available.
4. Declared expenses are provided.
5. Existing liabilities are captured.
6. Deposit amount is confirmed.
7. Property value estimate is available.
8. Loan purpose is clearly stated.

## Loan-to-Value Ratio
Loan-to-value ratio, or LVR, should be calculated as:

Loan amount divided by property value.

Applications with an LVR above 80 percent may require additional review.

## Debt-to-Income Ratio
Debt-to-income ratio, or DTI, should be calculated as:

Total debt divided by gross annual income.

Applications with high DTI should be flagged for human credit review.

## Human Review
The AI system must not approve or decline a home loan application. It can only recommend:
- Ready for assessment
- More information required
- Needs human credit review
""",

    "documents/policies/responsible_ai_policy.md": """# Responsible AI Policy

## Purpose
This policy ensures AI-generated lending support is explainable, auditable, and safe.

## Requirements
The AI system must:
1. Provide evidence for every recommendation.
2. Clearly state uncertainty.
3. Avoid unsupported claims.
4. Avoid using sensitive personal attributes.
5. Recommend human review when confidence is low.
6. Log all recommendations for audit purposes.

## Prohibited Behaviour
The AI system must not:
- Approve a loan.
- Decline a loan.
- Provide personal financial advice.
- Use protected or sensitive attributes.
- Invent policy references.
- Make recommendations without explanation.
""",

    "documents/procedures/application_review_procedure.md": """# Home Loan Application Review Procedure

## Standard Review Steps

When reviewing a home loan application, the analyst should check:

1. Applicant identity completeness
2. Income documents
3. Employment information
4. Expenses
5. Existing liabilities
6. Deposit amount
7. Property value
8. Requested loan amount
9. LVR
10. DTI
11. Relevant lending policy guidance

## Output Required
Each application review summary should include:
- Recommendation
- Key missing information
- Lending indicators
- Policy evidence
- Confidence level
- Human review requirement
"""
}

base_path = Path(PROJECT_NAME)
base_path.mkdir(exist_ok=True)

for folder in folders:
    (base_path / folder).mkdir(parents=True, exist_ok=True)

for file_path, content in files.items():
    full_path = base_path / file_path
    full_path.parent.mkdir(parents=True, exist_ok=True)
    full_path.write_text(content, encoding="utf-8")

print(f"Project '{PROJECT_NAME}' created successfully.")
print(f"Location: {base_path.resolve()}")