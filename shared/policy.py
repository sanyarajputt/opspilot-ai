POLICIES = {
    "amount_mismatch": """
Verify settlement ledger.
Check for processing fees.
Check for partial refunds.
Escalate if difference cannot be explained.
""",
    "date_mismatch": """
Settlement delays of 1-2 days are acceptable.
Beyond that requires manual verification.
""",
    "missing_transaction": """
Verify gateway logs.
Verify bank settlement file.
Check duplicate uploads.
"""
}


def get_policy(issue_type: str) -> str:
    return POLICIES.get(issue_type, "No policy found.")