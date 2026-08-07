from agents.supervisor import classify_case
from shared.schemas import Case

case = Case(
    case_id="CASE-001",
    case_type="reconciliation"
)

result = classify_case(case)

print(result)