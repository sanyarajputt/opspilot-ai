from langgraph.graph import StateGraph, END

from shared.models import WorkflowContext
from agents.workflow.nodes import (
    reconciliation_node,
    policy_node,
    investigator_node,
    decision_node,
)

builder = StateGraph(WorkflowContext)

builder.add_node("reconciliation", reconciliation_node)
builder.add_node("policy", policy_node)
builder.add_node("investigator", investigator_node)
builder.add_node("decision", decision_node)

builder.set_entry_point("reconciliation")

builder.add_edge("reconciliation", "policy")
builder.add_edge("policy", "investigator")
builder.add_edge("investigator", "decision")
builder.add_edge("decision", END)

graph = builder.compile()