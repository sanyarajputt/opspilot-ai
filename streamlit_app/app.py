import sys
from shared.investigator.investigator import investigate
from pathlib import Path
import os


sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
import tempfile
import pandas as pd

from agents.reconciliation.engine import load_data, reconcile

def issue_to_dict(issue):
    return {
        "Transaction ID": issue.transaction_id,
        "Merchant": issue.merchant,
        "Issue": issue.issue_type.replace("_", " ").title(),
        "Bank Amount": issue.bank_amount,
        "Gateway Amount": issue.gateway_amount,
        "Decision": "Human Review"
    }
st.set_page_config(
    page_title="OpsPilot AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------
# Sidebar
# -------------------------

with st.sidebar:

    st.title("OpsPilot AI")

    st.markdown("---")

    st.success("System Status\n\nOperational")

    st.markdown("### Navigation")

    st.button("Dashboard", use_container_width=True)
    st.button("Case Queue", use_container_width=True)
    st.button("Analytics", use_container_width=True)
    st.button("Settings", use_container_width=True)

    st.markdown("---")

    st.caption("Enterprise Merchant Operations Platform")

# -------------------------
# Header
# -------------------------

st.title("Merchant Operations Dashboard")

st.caption("AI-powered reconciliation, investigation and decision support")

st.divider()

# -------------------------
# KPI Cards
# -------------------------

c1, c2, c3, c4 = st.columns(4)

if "report" in st.session_state:

    report = st.session_state["report"]

    total = (
        len(report["matched"])
        + len(report["amount_mismatch"])
        + len(report["date_mismatch"])
        + len(report["missing_bank"])
        + len(report["missing_gateway"])
    )

    exceptions = (
        len(report["amount_mismatch"])
        + len(report["date_mismatch"])
        + len(report["missing_bank"])
        + len(report["missing_gateway"])
    )

    pending = (
        len(report["amount_mismatch"])
        + len(report["date_mismatch"])
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Transactions", total)
    c2.metric("Matched", len(report["matched"]))
    c3.metric("Exceptions", exceptions)
    c4.metric("Pending Review", pending)

st.divider()
if "report" in st.session_state:

    report = st.session_state["report"]

    st.divider()
    st.subheader("Exception Queue")

    rows = []

    for issue in report["amount_mismatch"]:
        rows.append(issue_to_dict(issue))

    for issue in report["date_mismatch"]:
        rows.append(issue_to_dict(issue))

    if rows:
        df = pd.DataFrame(rows)
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.success("No exceptions found.")
# -------------------------
# Upload Section
# -------------------------

left, right = st.columns(2)

with left:

    st.subheader("Bank Statement")

    bank = st.file_uploader(
        "Upload Bank CSV",
        type=["csv"]
    )

with right:

    st.subheader("Gateway Logs")

    gateway = st.file_uploader(
        "Upload Gateway CSV",
        type=["csv"]
    )



if st.button("Run AI Analysis", type="primary", use_container_width=True):

    if bank is None or gateway is None:
        st.error("Please upload both CSV files.")
        st.stop()

    with st.spinner("Running AI reconciliation workflow..."):

        with tempfile.NamedTemporaryFile(delete=False, suffix=".csv") as bank_file:
            bank_file.write(bank.getvalue())
            bank_path = bank_file.name

        with tempfile.NamedTemporaryFile(delete=False, suffix=".csv") as gateway_file:
            gateway_file.write(gateway.getvalue())
            gateway_path = gateway_file.name

        bank_df, gateway_df = load_data(bank_path, gateway_path)

        report = reconcile(bank_df, gateway_df)

        st.session_state["report"] = report

    st.success("Analysis completed.")

    if "report" in st.session_state:

     st.session_state["report"] = report

     

    st.divider()

    st.subheader("Reconciliation Summary")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Matched", len(report["matched"]))

    with c2:
        st.metric("Amount Mismatches", len(report["amount_mismatch"]))

    with c3:
        st.metric("Date Mismatches", len(report["date_mismatch"]))

    with c4:
        st.metric(
            "Missing",
            len(report["missing_bank"]) + len(report["missing_gateway"])
        )
st.divider()
st.subheader("Exception Queue")

rows = []

for issue in report["amount_mismatch"]:
    rows.append(issue_to_dict(issue))

for issue in report["date_mismatch"]:
    rows.append(issue_to_dict(issue))

df = pd.DataFrame(rows)

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)

selected = st.selectbox(
    "Select Case",
    rows,
    format_func=lambda x: f"{x['Transaction ID']} - {x['Issue']}"
)

issue = None

for i in report["amount_mismatch"]:
    if i.transaction_id == selected["Transaction ID"]:
        issue = i

for i in report["date_mismatch"]:
    if i.transaction_id == selected["Transaction ID"]:
        issue = i

if issue:

    with st.spinner("AI investigating..."):
        investigation = investigate(issue)

st.divider()

left, right = st.columns([2, 1])

with left:

    st.subheader("AI Investigation")

    st.markdown("### Summary")
    st.info(investigation.summary)

    st.markdown("### Root Cause")
    st.warning(investigation.root_cause)

    st.markdown("### Recommendation")
    st.success(investigation.recommendation)


with right:

    st.subheader("Decision")

    st.metric(
        "Confidence",
        f"{investigation.confidence*100:.0f}%"
    )

    st.metric(
        "Status",
        "HUMAN REVIEW"
    )

    st.metric(
        "Priority",
        "MEDIUM"
    )

st.divider()

st.subheader("Workflow Timeline")

timeline = [
    ("09:41", "Reconciliation Engine", "Amount mismatch detected"),
    ("09:41", "Policy Engine", "Policy retrieved"),
    ("09:42", "AI Investigator", "Investigation completed"),
    ("09:42", "Decision Engine", "Human review required"),
]

for time, actor, event in timeline:
    st.write(f"**{time}** • **{actor}** — {event}")

st.divider()

c1, c2, c3 = st.columns(3)

with c1:
    st.button("✅ Approve", use_container_width=True)

with c2:
    st.button("❌ Reject", use_container_width=True)

with c3:
    st.button("↩ Override", use_container_width=True)