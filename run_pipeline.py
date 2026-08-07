import json
import os
from shared.metrics import generate_metrics
from agents.reconciliation.engine import load_data, reconcile
from shared.models import CaseFile, WorkflowContext
from shared.investigator.investigator import investigate
from shared.decision import make_decision
from shared.timeline import add_event

bank_df, gateway_df = load_data(
    "data/synthetic/bank_statement.csv",
    "data/synthetic/gateway_logs.csv"
)

report = reconcile(bank_df, gateway_df)

if not report["amount_mismatch"]:
    print("No issues found.")
    exit()

all_issues = []

all_issues.extend(report["amount_mismatch"])
all_issues.extend(report["date_mismatch"])

cases = []

for issue in all_issues:

    case = CaseFile(issue=issue)

    context = WorkflowContext(case=case)

    add_event(
        context.case,
        "Matching Engine",
        f"{issue.issue_type} detected"
    )

    context.case.investigation = investigate(issue)

    add_event(
        context.case,
        "AI Investigator",
        "Root cause analysis completed"
    )

    context = make_decision(context)

    add_event(
        context.case,
        "Decision Engine",
        context.case.decision
    )

    cases.append(context.case)
    print("=" * 60)
    print(f"Processed {len(cases)} cases")
    print("=" * 60)

os.makedirs("outputs", exist_ok=True)

with open("outputs/cases.json", "w") as f:
    json.dump(
        [case.model_dump() for case in cases],
        f,
        indent=4
    )

print("\nSaved cases to outputs/cases.json")  

metrics = generate_metrics(cases)

with open("outputs/metrics.json", "w") as f:
    json.dump(metrics, f, indent=4)

print("Saved metrics to outputs/metrics.json")

for i, case in enumerate(cases, start=1):

    print(f"\nCASE {i}")
    print("-" * 40)

    print(case.model_dump_json(indent=4))
