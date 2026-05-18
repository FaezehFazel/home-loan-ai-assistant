def make_deterministic_recommendation(review: dict) -> dict:
    lvr = review["lvr"]["lvr_percent"]
    dti = review["dti"]["dti"]
    missing_items = review["missing_documents"]["missing_items"]
    employment_type = review["customer"]["employment_type"]

    risk_flags = []

    if lvr > 80:
        risk_flags.append("LVR above 80%")

    if dti > 6:
        risk_flags.append("DTI above 6")

    if len(missing_items) > 0:
        risk_flags.append("Missing required documents")

    if employment_type in ["Self-employed", "Contractor"]:
        risk_flags.append("Non-standard employment type")

    if len(missing_items) >= 2:
        recommendation = "More information required"
        risk_level = "High"
    elif lvr > 80 or dti > 6 or employment_type in ["Self-employed", "Contractor"]:
        recommendation = "Needs human credit review"
        risk_level = "Medium"
    else:
        recommendation = "Ready for assessment"
        risk_level = "Low"

    return {
        "recommendation": recommendation,
        "risk_level": risk_level,
        "risk_flags": risk_flags,
        "human_review_required": recommendation != "Ready for assessment",
    }