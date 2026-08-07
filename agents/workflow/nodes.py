from shared.policy import get_policy
from shared.investigator.investigator import investigate
from shared.decision import make_decision
from shared.timeline import add_event
from shared.models import WorkflowContext


def reconciliation_node(context: WorkflowContext):

    issue = context.case.issue

    add_event(
        context.case,
        "Reconciliation Engine",
        f"{issue.issue_type} detected"
    )

    context.current_step = "RECONCILIATION"

    return context


def policy_node(context: WorkflowContext):

    issue = context.case.issue

    context.metadata["policy"] = get_policy(
        issue.issue_type
    )

    add_event(
        context.case,
        "Policy Engine",
        "Policy retrieved"
    )

    context.current_step = "POLICY"

    return context


def investigator_node(context: WorkflowContext):

    issue = context.case.issue

    context.case.investigation = investigate(issue)

    add_event(
        context.case,
        "AI Investigator",
        "Investigation completed"
    )

    context.current_step = "INVESTIGATION"

    return context


def decision_node(context: WorkflowContext):

    context = make_decision(context)

    add_event(
        context.case,
        "Decision Engine",
        context.case.decision
    )

    context.current_step = "DECISION"

    return context