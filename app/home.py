import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="BC Wildfire Intelligence",
    page_icon="🔥",
    layout="wide"
)

# Load model evaluation results
metrics = pd.read_csv("outputs/model_metrics.csv")
best = metrics.loc[metrics["MAE"].idxmin()]

# Header
st.caption("DATA ANALYTICS CAPSTONE | SAIT")

st.title("🔥 BC Wildfire Intelligence")

st.subheader(
    "Historical Analytics, Climate Insights "
    "and Predictive Forecasting"
)

st.write(
    "An interactive analytics platform designed to "
    "explore wildfire activity, understand historical "
    "patterns and compare predictive forecasting "
    "models for British Columbia."
)

st.divider()

# Project overview
st.subheader("Project Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Canadian Wildfires", "413,334")
col2.metric("Canadian Area Burned", "127.20M ha")
col3.metric("Forecasting Models", len(metrics))
col4.metric("Forecast Horizon", "2030")

st.caption(
    "Canadian wildfire statistics cover 1950–2020."
)

st.divider()

# Interactive navigation
st.subheader("Explore the Platform")

col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.subheader("🔥 Wildfire Forecasting")
        st.write(
            "Explore monthly and annual wildfire "
            "predictions through 2030."
        )
        st.page_link(
            "pages/1_Wildfire_Forecasting.py",
            label="Explore Forecasts",
            icon="📈"
        )

    with st.container(border=True):
        st.subheader("📈 Historical Analysis")
        st.write(
            "Explore historical wildfire activity "
            "and seasonal patterns."
        )
        st.page_link(
            "pages/3_Historical_Analysis.py",
            label="Explore Historical Data",
            icon="📅"
        )

with col2:
    with st.container(border=True):
        st.subheader("📊 Model Comparison")
        st.write(
            "Compare forecasting models using "
            "MAE, RMSE and R²."
        )
        st.page_link(
            "pages/2_Model_Comparison.py",
            label="Compare Models",
            icon="📊"
        )

    with st.container(border=True):
        st.subheader("🌎 Power BI Dashboard")
        st.write(
            "Explore Canadian wildfire activity, "
            "climate and geographical insights."
        )
        st.page_link(
            "pages/4_Power_BI_Dashboard.py",
            label="Open Dashboard",
            icon="🌎"
        )

st.divider()

# Key research findings
st.subheader("Key Research Findings")

with st.container(border=True):
    st.caption("BEST PERFORMING MODEL BY MAE")
    st.header(best["Model"])

    col1, col2, col3 = st.columns(3)

    col1.metric("MAE", f"{best['MAE']:.2f}")
    col2.metric("RMSE", f"{best['RMSE']:.2f}")
    col3.metric("R²", f"{best['R²']:.2f}")

# Project limitations
with st.expander("Project Scope and Limitations"):
    st.write(
        "Forecasts are based on historical wildfire "
        "counts through 2020. The forecasting models "
        "do not directly incorporate climate variables. "
        "Predictions for 2021–2030 are model estimates, "
        "not verified observations or operational "
        "wildfire risk assessments."
    )

st.divider()

st.caption(
    "SAIT | Data Analytics Capstone Project | 2026"
)