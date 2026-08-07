from shared.schemas import Case


def extract_transactions(case: Case):
    """
    Extract transactions from the incoming case.

    For now, simply return whatever transactions
    are already present.
    """

    return case.transactions