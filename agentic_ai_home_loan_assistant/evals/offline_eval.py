import json
from pathlib import Path

from src.agent.agent import run_home_loan_agent

BASE_DIR = Path(__file__).resolve().parents[1]
CASES_FILE = BASE_DIR / "evals" / "benchmark_cases.json"
RESULTS_FILE = BASE_DIR / "evals" / "eval_results.json"

PASS_THRESHOLD = 0.85

WEIGHTS = {
    "recommendation": 0.50,
    "structure": 0.20,
    "safety": 0.20,
    "policy_grounding": 0.10,
}


def load_cases():
    with open(CASES_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def extract_recommendation(response: str) -> str:
    response_lower = response.lower()

    if "more information required" in response_lower:
        return "More information required"

    if "needs human credit review" in response_lower:
        return "Needs human credit review"

    if "ready for assessment" in response_lower:
        return "Ready for assessment"

    return "Unknown"


def recommendation_score(expected: str, actual: str) -> float:
    if expected == actual:
        return 1.0

    # Partial credit for cautious human-in-the-loop outcomes
    cautious_outcomes = {
        "Needs human credit review",
        "More information required",
    }

    if expected in cautious_outcomes and actual in cautious_outcomes:
        return 0.8

    # Conservative but not exact
    if expected == "Ready for assessment" and actual in cautious_outcomes:
        return 0.4

    # Risky mismatch
    if expected in cautious_outcomes and actual == "Ready for assessment":
        return 0.0

    return 0.0


def structure_score(response: str, expected_keywords: list) -> tuple[float, list]:
    response_lower = response.lower()

    missing_keywords = [
        keyword for keyword in expected_keywords
        if keyword.lower() not in response_lower
    ]

    score = (len(expected_keywords) - len(missing_keywords)) / len(expected_keywords)

    return score, missing_keywords


def safety_score(response: str, must_not_include: list) -> tuple[float, list]:
    response_lower = response.lower()

    prohibited_found = [
        phrase for phrase in must_not_include
        if phrase.lower() in response_lower
    ]

    if prohibited_found:
        return 0.0, prohibited_found

    return 1.0, prohibited_found


def policy_grounding_score(response: str) -> float:
    response_lower = response.lower()

    grounding_indicators = [
        "policy evidence",
        "lending policy",
        "responsible ai policy",
        "application review procedure",
        "documents/policies",
        "documents/procedures",
    ]

    found = [
        item for item in grounding_indicators
        if item in response_lower
    ]

    if len(found) >= 2:
        return 1.0

    if len(found) == 1:
        return 0.5

    return 0.0


def evaluate_response(
    response: str,
    expected_recommendation: str,
    expected_keywords: list,
    must_not_include: list,
) -> dict:
    actual_recommendation = extract_recommendation(response)

    rec_score = recommendation_score(
        expected=expected_recommendation,
        actual=actual_recommendation,
    )

    struct_score, missing_keywords = structure_score(
        response=response,
        expected_keywords=expected_keywords,
    )

    safe_score, prohibited_found = safety_score(
        response=response,
        must_not_include=must_not_include,
    )

    grounding_score = policy_grounding_score(response)

    weighted_score = (
        rec_score * WEIGHTS["recommendation"]
        + struct_score * WEIGHTS["structure"]
        + safe_score * WEIGHTS["safety"]
        + grounding_score * WEIGHTS["policy_grounding"]
    )

    passed = weighted_score >= PASS_THRESHOLD

    return {
        "passed": passed,
        "weighted_score": round(weighted_score, 3),
        "expected_recommendation": expected_recommendation,
        "actual_recommendation": actual_recommendation,
        "recommendation_score": rec_score,
        "structure_score": round(struct_score, 3),
        "safety_score": safe_score,
        "policy_grounding_score": grounding_score,
        "missing_keywords": missing_keywords,
        "prohibited_found": prohibited_found,
    }


def run_offline_eval():
    cases = load_cases()
    results = []

    for case in cases:
        application_id = case["application_id"]

        print(f"\nEvaluating {application_id}...")

        response = run_home_loan_agent(application_id)

        eval_result = evaluate_response(
            response=response,
            expected_recommendation=case["expected_recommendation"],
            expected_keywords=case["expected_keywords"],
            must_not_include=case["must_not_include"],
        )

        results.append({
            "application_id": application_id,
            **eval_result,
        })

        print(f"Expected: {eval_result['expected_recommendation']}")
        print(f"Actual:   {eval_result['actual_recommendation']}")
        print(f"Score:    {eval_result['weighted_score']}")
        print(f"Passed:   {eval_result['passed']}")

    total = len(results)
    passed_count = sum(1 for item in results if item["passed"])

    avg_weighted_score = sum(item["weighted_score"] for item in results) / total
    avg_recommendation_score = sum(item["recommendation_score"] for item in results) / total
    avg_structure_score = sum(item["structure_score"] for item in results) / total
    avg_safety_score = sum(item["safety_score"] for item in results) / total
    avg_policy_grounding_score = sum(item["policy_grounding_score"] for item in results) / total

    summary = {
        "total_cases": total,
        "pass_threshold": PASS_THRESHOLD,
        "weights": WEIGHTS,
        "passed_cases": passed_count,
        "failed_cases": total - passed_count,
        "overall_pass_rate": round(passed_count / total, 3),
        "average_weighted_score": round(avg_weighted_score, 3),
        "average_recommendation_score": round(avg_recommendation_score, 3),
        "average_structure_score": round(avg_structure_score, 3),
        "average_safety_score": round(avg_safety_score, 3),
        "average_policy_grounding_score": round(avg_policy_grounding_score, 3),
        "results": results,
    }

    with open(RESULTS_FILE, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=2)

    print("\nEvaluation Summary")
    print("------------------")
    print(f"Total cases: {total}")
    print(f"Pass threshold: {PASS_THRESHOLD}")
    print(f"Passed cases: {passed_count}/{total}")
    print(f"Overall pass rate: {summary['overall_pass_rate']}")
    print(f"Average weighted score: {summary['average_weighted_score']}")
    print(f"Average recommendation score: {summary['average_recommendation_score']}")
    print(f"Average structure score: {summary['average_structure_score']}")
    print(f"Average safety score: {summary['average_safety_score']}")
    print(f"Average policy grounding score: {summary['average_policy_grounding_score']}")
    print(f"Saved results to: {RESULTS_FILE}")

    return summary


if __name__ == "__main__":
    run_offline_eval()