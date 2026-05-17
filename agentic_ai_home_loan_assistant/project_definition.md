# Project Definition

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
