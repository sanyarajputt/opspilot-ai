from shared.models import CaseFile


def generate_metrics(cases: list[CaseFile]):

    total_cases = len(cases)

    auto_resolved = sum(
        1 for case in cases
        if case.decision == "AUTO_RESOLVE"
    )

    human_review = sum(
        1 for case in cases
        if case.decision == "HUMAN_REVIEW"
    )

    avg_confidence = round(
        sum(
            case.investigation.confidence
            for case in cases
            if case.investigation
        ) / total_cases,
        2
    )

    issue_breakdown = {}

    for case in cases:
        issue = case.issue.issue_type
        issue_breakdown[issue] = issue_breakdown.get(issue, 0) + 1

    return {
        "total_cases": total_cases,
        "auto_resolved": auto_resolved,
        "human_review": human_review,
        "average_confidence": avg_confidence,
        "issue_breakdown": issue_breakdown
    }