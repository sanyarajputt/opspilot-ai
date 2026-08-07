from shared.models import WorkflowContext


def make_decision(context: WorkflowContext) -> WorkflowContext:
    investigation = context.case.investigation

    if investigation is None:
        context.errors.append("Investigation missing")
        return context

    confidence = investigation.confidence

    if confidence >= 0.90:
        context.case.decision = "AUTO_RESOLVE"
        context.case.status = "COMPLETED"
        context.case.requires_human = False

    else:
        context.case.decision = "HUMAN_REVIEW"
        context.case.status = "PENDING_REVIEW"
        context.case.requires_human = True

    return context