from agents.graph import graph
from shared.models import (
    WorkflowContext,
    CaseFile,
    ReconciliationIssue,
)

issue = ReconciliationIssue(
    transaction_id="TXN003",
    issue_type="amount_mismatch",
    merchant="Cafe One",
    bank_amount=850,
    gateway_amount=900,
    bank_date="2026-08-01",
    gateway_date="2026-08-01",
)

context = WorkflowContext(
    case=CaseFile(issue=issue)
)

result = graph.invoke(context)

case = result["case"]

print(case.model_dump_json(indent=4))