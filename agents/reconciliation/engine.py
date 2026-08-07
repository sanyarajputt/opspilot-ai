import pandas as pd

from shared.models import ReconciliationIssue


def load_data(bank_file, gateway_file):
    bank_df = pd.read_csv(bank_file)
    gateway_df = pd.read_csv(gateway_file)

    return bank_df, gateway_df


def reconcile(bank_df, gateway_df):
    report = {
        "matched": [],
        "amount_mismatch": [],
        "date_mismatch": [],
        "missing_bank": [],
        "missing_gateway": []
    }

    bank_lookup = {
        row["transaction_id"]: row
        for _, row in bank_df.iterrows()
    }

    gateway_lookup = {
        row["transaction_id"]: row
        for _, row in gateway_df.iterrows()
    }

    all_ids = set(bank_lookup.keys()) | set(gateway_lookup.keys())

    for txn_id in sorted(all_ids):

        bank = bank_lookup.get(txn_id)
        gateway = gateway_lookup.get(txn_id)

        # Transaction exists only in gateway
        if bank is None:
            report["missing_bank"].append(txn_id)
            continue

        # Transaction exists only in bank
        if gateway is None:
            report["missing_gateway"].append(txn_id)
            continue

        # Amount mismatch
        if bank["amount"] != gateway["amount"]:
            report["amount_mismatch"].append(
                ReconciliationIssue(
                    transaction_id=txn_id,
                    issue_type="amount_mismatch",
                    merchant=bank["merchant"],
                    bank_amount=float(bank["amount"]),
                    gateway_amount=float(gateway["amount"]),
                    bank_date=str(bank["date"]),
                    gateway_date=str(gateway["date"])
                )
            )
            continue

        # Date mismatch
        if bank["date"] != gateway["date"]:
            report["date_mismatch"].append(
                ReconciliationIssue(
                    transaction_id=txn_id,
                    issue_type="date_mismatch",
                    merchant=bank["merchant"],
                    bank_amount=float(bank["amount"]),
                    gateway_amount=float(gateway["amount"]),
                    bank_date=str(bank["date"]),
                    gateway_date=str(gateway["date"])
                )
            )
            continue

        # Perfect match
        report["matched"].append(txn_id)

    return report