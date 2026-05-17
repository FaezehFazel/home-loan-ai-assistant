# step2_generate_synthetic_data.py

import pandas as pd
import random
from pathlib import Path

random.seed(42)

DATA_DIR = Path("agentic_ai_home_loan_assistant/data")
DATA_DIR.mkdir(parents=True, exist_ok=True)

employment_types = [
    "Permanent full-time",
    "Permanent part-time",
    "Contractor",
    "Self-employed",
]

loan_purposes = [
    "Owner occupied purchase",
    "Investment property purchase",
    "Owner occupied refinance",
    "Investment refinance",
]

property_locations = [
    "Melbourne",
    "Sydney",
    "Brisbane",
    "Perth",
    "Adelaide",
]

liability_types = [
    "Credit Card",
    "Car Loan",
    "Personal Loan",
    "HECS",
]

applications = []
customers = []
liabilities = []
property_valuations = []

NUM_RECORDS = 120

for i in range(1, NUM_RECORDS + 1):

    app_id = f"APP-{i:03d}"
    cust_id = f"CUST-{i:03d}"

    gross_income = random.randint(70000, 300000)
    existing_debt = random.randint(0, 500000)
    monthly_expenses = random.randint(1800, 9000)

    property_value = random.randint(450000, 1800000)
    loan_amount = random.randint(250000, int(property_value * 0.97))
    deposit = property_value - loan_amount

    identity_complete = random.random() > 0.05
    income_docs = random.random() > 0.12
    employment_available = random.random() > 0.08
    expenses_declared = random.random() > 0.10
    liabilities_declared = random.random() > 0.07
    valuation_available = random.random() > 0.06

    applications.append({
        "application_id": app_id,
        "customer_id": cust_id,
        "loan_amount": loan_amount,
        "property_value": property_value,
        "deposit_amount": deposit,
        "loan_purpose": random.choice(loan_purposes),
        "identity_complete": identity_complete,
        "income_documents_provided": income_docs,
        "employment_details_available": employment_available,
        "expenses_declared": expenses_declared,
        "liabilities_declared": liabilities_declared,
        "property_valuation_available": valuation_available,
    })

    customers.append({
        "customer_id": cust_id,
        "gross_annual_income": gross_income,
        "total_existing_debt": existing_debt,
        "monthly_expenses": monthly_expenses,
        "employment_type": random.choice(employment_types),
        "employment_length_years": random.randint(0, 20),
        "age": random.randint(23, 65),
        "dependants": random.randint(0, 4),
    })

    num_liabilities = random.randint(0, 3)

    for j in range(num_liabilities):
        liabilities.append({
            "customer_id": cust_id,
            "liability_type": random.choice(liability_types),
            "amount": random.randint(3000, 80000),
            "monthly_repayment": random.randint(100, 2000),
        })

    property_valuations.append({
        "application_id": app_id,
        "property_address": f"{random.randint(1, 250)} Example Street",
        "city": random.choice(property_locations),
        "valuation_amount": property_value,
        "valuation_source": random.choice([
            "Automated valuation",
            "Desktop valuation",
            "Full valuation",
        ]),
    })

applications_df = pd.DataFrame(applications)
customers_df = pd.DataFrame(customers)
liabilities_df = pd.DataFrame(liabilities)
property_df = pd.DataFrame(property_valuations)

applications_df.to_csv(DATA_DIR / "applications.csv", index=False)
customers_df.to_csv(DATA_DIR / "customers.csv", index=False)
liabilities_df.to_csv(DATA_DIR / "liabilities.csv", index=False)
property_df.to_csv(DATA_DIR / "property_valuations.csv", index=False)

print("Synthetic banking datasets created successfully.")
print(f"Applications: {len(applications_df)}")
print(f"Customers: {len(customers_df)}")
print(f"Liabilities: {len(liabilities_df)}")
print(f"Property valuations: {len(property_df)}")