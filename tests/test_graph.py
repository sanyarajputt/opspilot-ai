from agents.graph import graph
from shared.schemas import Case

case = Case(
    case_id="CASE-001",
    case_type="reconciliation"
)

result = graph.invoke(
    {
        "case": case,
        "route": ""
    }
)

print(result["route"])