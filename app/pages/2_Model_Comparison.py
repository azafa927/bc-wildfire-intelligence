import streamlit as st
import pandas as pd
import plotly.express as px


MODEL_COLORS = {
    "Holt-Winters": "#E76F51",
    "SARIMA": "#F4A261",
    "Linear Regression": "#94A3B8",
    "Random Forest": "#2A9D8F",
    "XGBoost": "#E9C46A"
}

# Page configuration
st.set_page_config(
    page_title="Model Comparison",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Forecasting Model Comparison")

st.write(
    "Compare the predictive performance of all five "
    "wildfire forecasting models."
)

# Load model evaluation results
metrics = pd.read_csv("outputs/model_metrics.csv")

# Identify the best model based on MAE
best = metrics.loc[metrics["MAE"].idxmin()]

# Display best model metrics
st.subheader("Best Performing Model — " + best["Model"])

col1, col2, col3 = st.columns(3)

col1.metric("MAE", f"{best['MAE']:.2f}")
col2.metric("RMSE", f"{best['RMSE']:.2f}")
col3.metric("R²", f"{best['R²']:.2f}")

st.divider()

# Interactive metric selection
st.sidebar.header("Comparison Settings")

selected_metric = st.sidebar.radio(
    "Select Evaluation Metric",
    ["MAE", "RMSE", "R²"]
)

# Sort models by performance
sorted_metrics = metrics.sort_values(
    selected_metric,
    ascending=(selected_metric != "R²")
)

# Create interactive comparison chart
fig = px.bar(
    sorted_metrics,
    x="Model",
    y=selected_metric,
    color="Model",
    color_discrete_map=MODEL_COLORS,
    text_auto=".2f",
    title=f"Model Comparison by {selected_metric}"
)

fig.update_layout(
    showlegend=False,
    xaxis_title="Forecasting Model",
    bargap=0.25
)

st.plotly_chart(fig, width="stretch")

st.subheader("Model Evaluation Results")
st.dataframe(
    sorted_metrics,
    width="stretch",
    hide_index=True,
    column_config={
        "MAE": st.column_config.NumberColumn(format="%.2f"),
        "RMSE": st.column_config.NumberColumn(format="%.2f"),
        "R²": st.column_config.NumberColumn(format="%.2f")
    }
)
# Explain evaluation metrics
st.subheader("Understanding the Metrics")

with st.expander("Mean Absolute Error (MAE)"):
    st.write(
        "Measures the average absolute prediction error. "
        "Lower values indicate better performance."
    )

with st.expander("Root Mean Squared Error (RMSE)"):
    st.write(
        "Measures prediction error while placing greater "
        "emphasis on large errors. Lower values are better."
    )

with st.expander("R-Squared (R²)"):
    st.write(
        "Measures performance relative to predicting the "
        "average observed value. Higher values are better."
    )

st.info(
    "Models were evaluated using historical observations "
    "from 2014 to 2020, with training data through 2013."
)