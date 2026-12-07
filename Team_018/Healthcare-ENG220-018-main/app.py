import streamlit as st
import pandas as pd
import plotly.express as px


st.sidebar.title("Healthcare Access Dashboard")

st.sidebar.markdown("---")

# Team Members
st.sidebar.markdown("""
### Group 18

- Lily Maes
- Aubriana Martinez
- Sam Martin
- Sam Esparza
""")

st.sidebar.markdown("---")

st.sidebar.markdown("""
### Project Focus
- Healthcare Accessibility
- Insurance Coverage
- Transportation Barriers
- Income & Poverty Analysis
- Proposed Solutions
""")

st.sidebar.markdown("---")

st.sidebar.markdown("""
### Course

ENG 220
Section: 001

Healthcare Access Project
""")


st.title("Healthcare Access in Cuba, New Mexico")


# Project Overview
st.header("Project Overview")

st.write("""
This project analyzes healthcare accessibility in Cuba, New Mexico. 
Our research focuses on healthcare services, insurance coverage, 
income levels, transportation barriers, and possible solutions 
to improve healthcare access in rural communities.
""")

# Healthcare Challenges
st.header("Healthcare Challenges")

st.write("""
- No full-service hospital in Cuba, NM
- Travel long distances for specialized care
- Transportation limitations
- Healthcare provider shortages
- Finanical and insurance barriers
""")

# Insurance Coverage Results
st.header("Insurance Coverage Results")

col1, col2, col3 = st.columns(3)
with col1:
  st.metric("Population Analyzed", "4,876")
with col2:
  st.metric(
    label = "Insured Residents", 
    value = "4,313")
with col3:
  st.metric(
    label = "Uninsured Residents", 
    value = "563")

st.write("""
88.5% of residents have health insurance coverage,
while 11.5% remain uninsured.
""")

insurance_df = pd.DataFrame({
  "Category" : ["Insured", "Uninsured"],
  "Population" : [4313, 563]
})

fig = px.pie(
    insurance_df,
    values="Population",
    names="Category",
    title="Insurance Coverage Distribution"
)

st.plotly_chart(fig, use_container_width=True)
