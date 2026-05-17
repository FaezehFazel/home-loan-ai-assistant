import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"


def load_csv(file_name: str) -> pd.DataFrame:
    file_path = DATA_DIR / file_name

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    return pd.read_csv(file_path)


def get_application(application_id: str) -> dict:
    applications = load_csv("applications.csv")

    result = applications[applications["application_id"] == application_id]

    if result.empty:
        return {"error": f"Application {application_id} not found"}

    return result.iloc[0].to_dict()


def get_customer(customer_id: str) -> dict:
    customers = load_csv("customers.csv")

    result = customers[customers["customer_id"] == customer_id]

    if result.empty:
        return {"error": f"Customer {customer_id} not found"}

    return result.iloc[0].to_dict()


def get_customer_liabilities(customer_id: str) -> list:
    liabilities = load_csv("liabilities.csv")

    result = liabilities[liabilities["customer_id"] == customer_id]

    return result.to_dict(orient="records")


def get_property_valuation(application_id: str) -> dict:
    valuations = load_csv("property_valuations.csv")

    result = valuations[valuations["application_id"] == application_id]

    if result.empty:
        return {"error": f"Property valuation for {application_id} not found"}

    return result.iloc[0].to_dict()


def calculate_lvr(application_id: str) -> dict:
    application = get_application(application_id)

    if "error" in application:
        return application

    loan_amount = application["loan_amount"]
    property_value = application["property_value"]

    if property_value == 0:
        return {"error": "Property value cannot be zero"}

    lvr = loan_amount / property_value

    return {
        "application_id": application_id,
        "loan_amount": loan_amount,
        "property_value": property_value,
        "lvr": round(lvr, 3),
        "lvr_percent": round(lvr * 100, 1),
    }


def calculate_dti(application_id: str) -> dict:
    application = get_application(application_id)

    if "error" in application:
        return application

    customer = get_customer(application["customer_id"])

    if "error" in customer:
        return customer

    total_debt = application["loan_amount"] + customer["total_existing_debt"]
    annual_income = customer["gross_annual_income"]

    if annual_income == 0:
        return {"error": "Annual income cannot be zero"}

    dti = total_debt / annual_income

    return {
        "application_id": application_id,
        "customer_id": application["customer_id"],
        "total_debt": total_debt,
        "gross_annual_income": annual_income,
        "dti": round(dti, 2),
    }


def check_missing_documents(application_id: str) -> dict:
    application = get_application(application_id)

    if "error" in application:
        return application

    required_fields = {
        "identity_complete": "Identity information",
        "income_documents_provided": "Income documents",
        "employment_details_available": "Employment details",
        "expenses_declared": "Declared expenses",
        "liabilities_declared": "Declared liabilities",
        "property_valuation_available": "Property valuation",
    }

    missing_items = []

    for field, label in required_fields.items():
        if not bool(application[field]):
            missing_items.append(label)

    return {
        "application_id": application_id,
        "missing_items": missing_items,
        "is_complete": len(missing_items) == 0,
    }


def review_application_basic(application_id: str) -> dict:
    application = get_application(application_id)

    if "error" in application:
        return application

    customer = get_customer(application["customer_id"])
    liabilities = get_customer_liabilities(application["customer_id"])
    valuation = get_property_valuation(application_id)
    lvr = calculate_lvr(application_id)
    dti = calculate_dti(application_id)
    missing_docs = check_missing_documents(application_id)

    risk_flags = []

    if lvr.get("lvr_percent", 0) > 80:
        risk_flags.append("LVR above 80%")

    if dti.get("dti", 0) > 6:
        risk_flags.append("High debt-to-income ratio")

    if len(missing_docs["missing_items"]) > 0:
        risk_flags.append("Missing required application information")

    if customer.get("employment_type") in ["Self-employed", "Contractor"]:
        risk_flags.append("Non-standard employment type")

    if len(risk_flags) == 0:
        recommendation = "Ready for assessment"
    elif len(risk_flags) <= 2:
        recommendation = "Needs human credit review"
    else:
        recommendation = "More information required"

    return {
        "application": application,
        "customer": customer,
        "liabilities": liabilities,
        "property_valuation": valuation,
        "lvr": lvr,
        "dti": dti,
        "missing_documents": missing_docs,
        "risk_flags": risk_flags,
        "recommendation": recommendation,
    }


if __name__ == "__main__":
    result = review_application_basic("APP-001")

    print("\nApplication Review Result")
    print("-------------------------")
    print(f"Recommendation: {result['recommendation']}")
    print(f"LVR: {result['lvr']['lvr_percent']}%")
    print(f"DTI: {result['dti']['dti']}")
    print(f"Risk flags: {result['risk_flags']}")
    print(f"Missing documents: {result['missing_documents']['missing_items']}")