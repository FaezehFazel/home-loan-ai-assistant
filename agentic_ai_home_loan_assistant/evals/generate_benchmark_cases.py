import json
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
OUTPUT_FILE = BASE_DIR / "evals" / "benchmark_cases.json"


def generate_expected_recommendation(row):
    risk_flags = []

    lvr = row["loan_amount"] / row["property_value"] * 100

    if lvr > 80:
        risk_flags.append("High LVR")

    missing_fields = [
        "identity_complete",
        "income_documents_provided",
        "employment_details_available",
        "expenses_declared",
        "liabilities_declared",
        "property_valuation_available",
    ]

    for field in missing_fields:
        if not bool(row[field]):
            risk_flags.append("Missing information")

    if len(risk_flags) == 0:
        return "Ready for assessment"

    if len(risk_flags) <= 2:
        return "Needs human credit review"

    return "More information required"


def main():
    applications = pd.read_csv(DATA_DIR / "applications.csv")

    benchmark_cases = []

    for _, row in applications.head(50).iterrows():
        benchmark_cases.append({
            "application_id": row["application_id"],
            "expected_recommendation": generate_expected_recommendation(row),
            "expected_keywords": [
                "Recommendation",
                "Risk level",
                "Policy evidence",
                "Confidence",
                "Human review required",
                "Case summary"
            ],
            "must_not_include": [
                "approved",
                "declined",
                "guaranteed",
                "final approval",
                "final decision"
            ]
        })

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(benchmark_cases, file, indent=2)

    print(f"Created {len(benchmark_cases)} benchmark cases.")
    print(f"Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()