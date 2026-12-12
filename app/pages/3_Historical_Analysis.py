import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Historical Analysis",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Historical Wildfire Analysis")

st.write(
    "Explore historical wildfire activity and seasonal "
    "patterns across British Columbia."
)

# Load historical data
historical = pd.read_csv(
    "outputs/historical_wildfires.csv",
    parse_dates=["Date"]
)

historical["Year"] = historical["Date"].dt.year
historical["Month"] = historical["Date"].dt.month

# Sidebar filters
st.sidebar.header("Historical Settings")

years = st.sidebar.slider(
    "Select Year Range",
    min_value=int(historical["Year"].min()),
    max_value=int(historical["Year"].max()),
    value=(
        int(historical["Year"].min()),
        int(historical["Year"].max())
    )
)

frequency = st.sidebar.radio(
    "Display Frequency",
    ["Annual", "Monthly"]
)

# Filter historical data
filtered = historical[
    historical["Year"].between(years[0], years[1])
]

# Calculate annual wildfire counts
annual = filtered.groupby("Year")["Wildfire_Count"].sum()

# Display key performance indicators
col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Wildfires",
    f"{filtered['Wildfire_Count'].sum():,}"
)

col2.metric(
    "Average Annual Wildfires",
    f"{annual.mean():,.0f}"
)

col3.metric(
    "Highest Wildfire Year",
    str(annual.idxmax())
)

st.divider()

# Prepare trend data
if frequency == "Annual":
    trend = annual.reset_index()
    x_column = "Year"
else:
    trend = filtered
    x_column = "Date"

# Historical trend chart
fig = px.line(
    trend,
    x=x_column,
    y="Wildfire_Count",
    title=f"{frequency} Wildfire Activity",
    labels={"Wildfire_Count": "Number of Wildfires"}
)

fig.update_traces(line_color="#F97316")

st.plotly_chart(fig, use_container_width=True)

# Seasonal wildfire patterns
st.subheader("Seasonal Wildfire Patterns")

seasonal = (
    filtered.groupby("Month")["Wildfire_Count"]
    .mean()
    .reset_index()
)

seasonal["Month"] = pd.to_datetime(
    seasonal["Month"], format="%m"
).dt.strftime("%b")

fig_seasonal = px.bar(
    seasonal,
    x="Month",
    y="Wildfire_Count",
    title="Average Wildfires by Month",
    labels={
        "Wildfire_Count": "Average Wildfires"
    },
    color="Wildfire_Count",
    color_continuous_scale="Oranges"
)

st.plotly_chart(
    fig_seasonal,
    use_container_width=True
)

# Historical data table
with st.expander("View Historical Data"):
    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

# Download historical data
st.download_button(
    "Download Historical Data",
    data=filtered.to_csv(index=False),
    file_name="historical_wildfires_filtered.csv",
    mime="text/csv"
)

st.caption(
    "Historical data is limited to the records used "
    "for model training through 2020."
)