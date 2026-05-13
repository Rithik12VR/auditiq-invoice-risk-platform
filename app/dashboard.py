import pandas as pd
import streamlit as st
from pathlib import Path


DATA_PATH = Path("data/risk_scored_transactions.csv")
DQ_PATH = Path("data/data_quality_report.csv")


st.set_page_config(
    page_title="AuditIQ - Invoice Risk Platform",
    layout="wide"
)

st.title("AuditIQ: Invoice Risk Intelligence Platform")
st.caption("Fraud-risk scoring, data quality monitoring, and reviewer-ready explanations")

if not DATA_PATH.exists():
    st.error("Risk scored data not found. Run: python src/risk_engine.py")
    st.stop()

df = pd.read_csv(DATA_PATH)

st.subheader("Risk Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Transactions", len(df))
col2.metric("High Risk", int((df["risk_level"] == "High").sum()))
col3.metric("Medium Risk", int((df["risk_level"] == "Medium").sum()))
col4.metric("Avg Risk Score", round(df["risk_score"].mean(), 2))

st.divider()

left, right = st.columns([2, 1])

with left:
    st.subheader("Reviewer Queue")

    risk_filter = st.multiselect(
        "Filter by risk level",
        options=sorted(df["risk_level"].unique()),
        default=sorted(df["risk_level"].unique())
    )

    filtered = df[df["risk_level"].isin(risk_filter)]

    st.dataframe(
        filtered[
            [
                "transaction_id",
                "vendor",
                "amount",
                "region",
                "transaction_date",
                "risk_score",
                "risk_level",
                "risk_reasons",
            ]
        ],
        use_container_width=True,
        height=400
    )

with right:
    st.subheader("Risk Distribution")
    risk_counts = df["risk_level"].value_counts().reset_index()
    risk_counts.columns = ["risk_level", "count"]
    st.bar_chart(risk_counts.set_index("risk_level"))

    st.subheader("High Risk by Region")
    region_risk = (
        df[df["risk_level"] == "High"]
        .groupby("region")
        .size()
        .reset_index(name="count")
    )
    if not region_risk.empty:
        st.bar_chart(region_risk.set_index("region"))
    else:
        st.info("No high-risk transactions found.")

st.divider()

st.subheader("Data Quality Report")

if DQ_PATH.exists():
    dq = pd.read_csv(DQ_PATH)
    st.dataframe(dq, use_container_width=True)
else:
    st.warning("Data quality report not found. Run: python src/data_quality.py")

st.divider()

st.subheader("Sample Reviewer Explanation")

sample_high_risk = df[df["risk_level"] == "High"]

if not sample_high_risk.empty:
    row = sample_high_risk.iloc[0]

    st.markdown(
        f"""
        **Transaction ID:** {row['transaction_id']}  
        **Vendor:** {row['vendor']}  
        **Amount:** ${row['amount']}  
        **Risk Score:** {row['risk_score']}  
        **Risk Level:** {row['risk_level']}  

        **Why this was flagged:**  
        {row['risk_reasons']}
        """
    )
else:
    st.info("No high-risk transaction available for explanation.")