import streamlit as st
import streamlit.components.v1 as components

# Page configuration
st.set_page_config(
    page_title="Power BI Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Wildfire and Climate Analytics")

st.write(
    "Explore our interactive Power BI dashboard "
    "covering Canadian wildfire activity, climate "
    "trends and geographical analysis."
)

# Power BI secure embed URL
powerbi_url = "https://app.powerbi.com/reportEmbed?reportId=23c4abc7-de15-4391-9317-b35c646f75ad&autoAuth=true&ctid=f52f2183-9f67-4ad2-b656-6f754fe196cb"

# Embed Power BI dashboard
components.iframe(
    powerbi_url,
    height=850,
    scrolling=True
)

# Open report directly if embedding fails
st.link_button(
    "Open Power BI Report",
    powerbi_url
)

st.caption(
    "Access requires an authorized Microsoft Power BI account."
)