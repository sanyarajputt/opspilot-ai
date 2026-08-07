from shared.investigator.investigator import investigate
from shared.models import ReconciliationIssue


issue = ReconciliationIssue(
    transaction_id="TXN003",
    issue_type="amount_mismatch",
    merchant="Cafe One",
    bank_amount=850,
    gateway_amount=900,
    bank_date="2026-08-01",
    gateway_date="2026-08-01"
)

result = investigate(issue)

print(result.model_dump_json(indent=4))