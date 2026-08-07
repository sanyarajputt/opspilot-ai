from shared.llm import llm
from shared.models import (
    ReconciliationIssue,
    InvestigationResult,
)
from shared.policy import get_policy

structured_llm = llm.with_structured_output(
    InvestigationResult
)

SYSTEM_PROMPT = """
You are a Senior Merchant Operations Analyst.

Use the provided policy while investigating.

Never invent facts.

Return structured output.
"""


def investigate(issue: ReconciliationIssue):

    policy = get_policy(issue.issue_type)

    prompt = f"""
POLICY
------
{policy}

TRANSACTION
-----------
Transaction ID: {issue.transaction_id}

Merchant: {issue.merchant}

Issue: {issue.issue_type}

Bank Amount: {issue.bank_amount}

Gateway Amount: {issue.gateway_amount}

Bank Date: {issue.bank_date}

Gateway Date: {issue.gateway_date}
"""

    return structured_llm.invoke(
        SYSTEM_PROMPT + "\n\n" + prompt
    )