import os
import sys

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )
    )
)

from shared.llm import llm
from shared.models import (
    ReconciliationIssue,
    InvestigationResult,
)
from shared.policy_retriever import retrieve_policy

structured_llm = llm.with_structured_output(
    InvestigationResult
)

SYSTEM_PROMPT = """
You are a Senior Merchant Operations Analyst.

Investigate the transaction using ONLY:
1. The transaction data provided.
2. The retrieved policy evidence provided.

Do not invent facts or introduce unsupported explanations.

For possible causes:
- Only include causes explicitly supported by the transaction data or retrieved policy.
- If the available evidence is insufficient to determine the root cause, say so.
- Do not assume facts such as tips, POS errors, system failures, refunds, or fees unless supported by the provided evidence or policy.

Your recommendation must be consistent with the retrieved policy.

Return structured output.
"""


def investigate(issue: ReconciliationIssue):

    policy = retrieve_policy(
    f"""
    Issue type: {issue.issue_type}
    Merchant: {issue.merchant}
    Bank amount: {issue.bank_amount}
    Gateway amount: {issue.gateway_amount}
    Bank date: {issue.bank_date}
    Gateway date: {issue.gateway_date}
    """
)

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