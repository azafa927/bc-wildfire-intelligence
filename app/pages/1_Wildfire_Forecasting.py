import streamlit as st
import pandas as pd
import plotly.express as px

# Consistent forecasting model colours
MODEL_COLORS = {
    "Holt-Winters": "#E76F51",
    "SARIMA": "#F4A261",
    "Linear Regression": "#94A3B8",
    "Random Forest": "#2A9D8F",
    "XGBoost": "#E9C46A"
}
# Page configuration
st.set_page_config(
    page_title="Wildfire Forecasting",
    page_icon="🔥",
    layout="wide"
)

st.title("🔥 BC Wildfire Forecasting")

st.write(
    "Explore and compare wildfire forecasts "
    "from five predictive models."
)

# Load forecasting data
forecasts = pd.read_csv(
    "outputs/wildfire_forecasts.csv",
    parse_dates=["Date"]
)

# Sidebar filters
st.sidebar.header("Forecast Settings")

models = st.sidebar.multiselect(
    "Select Forecasting Models",
    options=forecasts.columns[1:].tolist(),
    default=["Holt-Winters"]
)

years = st.sidebar.slider(
    "Forecast Year Range",
    min_value=2021,
    max_value=2030,
    value=(2021, 2030)
)

frequency = st.sidebar.radio(
    "Display Frequency",
    ["Monthly", "Annual"]
)

# Filter the forecast period
filtered = forecasts[
    forecasts["Date"].dt.year.between(years[0], years[1])
]

if not models:
    st.warning("Please select at least one forecasting model.")
    st.stop()

filtered = filtered[["Date"] + models]

# Aggregate annual forecasts if selected
if frequency == "Annual":
    filtered = (
        filtered.set_index("Date")
        .resample("YS").sum()
        .reset_index()
    )

# Create interactive chart
fig = px.line(
    filtered,
    x="Date",
    y=models,
    color_discrete_map=MODEL_COLORS,
    title=f"{frequency} Wildfire Forecasts",
    labels={
        "value": "Predicted Wildfires",
        "variable": "Forecasting Model"
    }
)

fig.update_traces(line=dict(width=2.5))

fig.update_layout(
    hovermode="x unified",
    legend_title_text="Forecasting Model"
)

st.plotly_chart(fig, width="stretch")

# Display forecast data
st.subheader("Forecast Results")

# Create a formatted copy for display
display_data = filtered.copy()

# Format dates based on selected frequency
if frequency == "Annual":
    display_data["Date"] = display_data["Date"].dt.strftime("%Y")
else:
    display_data["Date"] = display_data["Date"].dt.strftime("%b %Y")

# Display forecast results
st.dataframe(
    display_data,
    width="stretch",
    hide_index=True,
    column_config={
        model: st.column_config.NumberColumn(
            format="%.2f"
        )
        for model in models
    }
)

# Download results
st.download_button(
    label="Download Forecast Results",
    data=filtered.to_csv(index=False),
    file_name="selected_wildfire_forecasts.csv",
    mime="text/csv"
)

st.info(
    "These forecasts were generated using historical "
    "wildfire records through 2020. They do not "
    "directly incorporate climate variables."
)