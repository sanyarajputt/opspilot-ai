from shared.schemas import Case
from shared.llm import llm


def classify_case(case: Case) -> str:
    prompt = f"""
You are the supervisor of a fintech multi-agent system.

Your job is to decide which specialist should handle the case.

Possible routes:
- reconciliation
- disputes
- onboarding

Case Type:
{case.case_type}

Reply with ONLY one word:
reconciliation
or
disputes
or
onboarding
"""

    response = llm.invoke(prompt)

    return response.content.strip().lower()