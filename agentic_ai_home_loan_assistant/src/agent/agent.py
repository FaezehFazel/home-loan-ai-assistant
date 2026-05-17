from dotenv import load_dotenv
from openai import OpenAI

from src.tools.application_tools import review_application_basic
from src.rag.retriever import search_policy
from src.agent.prompts import SYSTEM_PROMPT
from src.guardrails.responsible_ai import apply_guardrails

load_dotenv()

client = OpenAI()


def run_home_loan_agent(application_id: str) -> str:
    application_review = review_application_basic(application_id)

    if "error" in application_review:
        return application_review["error"]

    policy_results = search_policy(
        "home loan application readiness LVR DTI missing documents human credit review responsible AI",
        k=4,
    )

    policy_context = "\n\n".join(
        [
            f"Source: {item['source']}\nContent: {item['content']}"
            for item in policy_results
        ]
    )

    user_prompt = f"""
Review this home loan application.

Application ID:
{application_id}

Application review data:
{application_review}

Relevant policy evidence:
{policy_context}

Return the answer in this structure:

Recommendation:
Risk level:
Key reasons:
Policy evidence:
Confidence:
Human review required:
Case summary:
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.2,
    )

    final_response = response.choices[0].message.content

    guardrail_result = apply_guardrails(final_response)

    if not guardrail_result["passed"]:
        return f"""
Guardrail check failed.

Prohibited language found:
{guardrail_result["prohibited_found"]}

Missing required sections:
{guardrail_result["missing_sections"]}

Original response:
{final_response}
"""

    return final_response