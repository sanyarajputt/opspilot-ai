from agents.reconciliation.engine import load_data, reconcile


bank_df, gateway_df = load_data(
    "data/synthetic/bank_statement.csv",
    "data/synthetic/gateway_logs.csv"
)

report = reconcile(bank_df, gateway_df)

print("=" * 40)
print("RECONCILIATION REPORT")
print("=" * 40)

print(f"\n Matched               : {len(report['matched'])}")
print(f"  Amount Mismatch      : {len(report['amount_mismatch'])}")
print(f"  Date Mismatch        : {len(report['date_mismatch'])}")
print(f"  Missing in Bank      : {len(report['missing_bank'])}")
print(f"  Missing in Gateway   : {len(report['missing_gateway'])}")

print("\nMatched Transactions")
print(report["matched"])

print("\nAmount Mismatches")
print(report["amount_mismatch"])

print("\nDate Mismatches")
print(report["date_mismatch"])

print("\nMissing in Bank")
print(report["missing_bank"])

print("\nMissing in Gateway")
print(report["missing_gateway"])