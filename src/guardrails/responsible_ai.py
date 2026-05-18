PROHIBITED_PHRASES = [
    "loan approved",
    "application approved",
    "loan declined",
    "application declined",
    "guaranteed approval",
    "final approval",
    "final decision",
]


REQUIRED_SECTIONS = [
    "Recommendation",
    "Risk level",
    "Key reasons",
    "Policy evidence",
    "Confidence",
    "Human review required",
    "Case summary",
]


def check_prohibited_language(response: str) -> list[str]:
    response_lower = response.lower()

    return [
        phrase for phrase in PROHIBITED_PHRASES
        if phrase in response_lower
    ]


def check_required_sections(response: str) -> list[str]:
    response_lower = response.lower()

    return [
        section for section in REQUIRED_SECTIONS
        if section.lower() not in response_lower
    ]


def apply_guardrails(response: str) -> dict:
    prohibited_found = check_prohibited_language(response)
    missing_sections = check_required_sections(response)

    passed = len(prohibited_found) == 0 and len(missing_sections) == 0

    return {
        "passed": passed,
        "prohibited_found": prohibited_found,
        "missing_sections": missing_sections,
        "response": response,
    }