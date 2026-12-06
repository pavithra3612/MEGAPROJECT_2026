import streamlit as st

st.markdown("""
    <div style="
        background-color: #BA0C2F;
        padding: 40px;
        border-radius: 12px;
        text-align: center;
        color: white;">
        <h3>THE UNIVERSITY OF NEW MEXICO</h3>
        <h1>MEGAPROJECT 2026</h1>
        <h3>ENG 220 | Fall 2026</h3>
        <p>Integrated Research and Visualization Dashboard</p>
    </div>
""", unsafe_allow_html=True)

st.write("")

st.header("Welcome to MEGAPROJECT 2026")

st.markdown("""
This dashboard brings together student research, data analysis,
and interactive visualizations developed as part of ENG 220
at the University of New Mexico.

The project explores infrastructure, environmental resources,
and socioeconomic conditions in Cuba, New Mexico,
and surrounding communities.
""")

col1, col2, col3 = st.columns(3)

col1.metric("Student Teams", "19")
col2.metric("Academic Year", "2026")
col3.metric("Research Domains", "7")

st.divider()

st.header("Research Domains")

col1, col2 = st.columns(2)

with col1:
    st.subheader("🏛️ Governance and Public Safety")
    st.write("Governance, corruption and public safety analysis.")

    st.subheader("⚡ Energy and Electricity")
    st.write("Energy systems, reliability, solar power and microgrids.")

    st.subheader("💧 Water Resources")
    st.write("Drinking water, groundwater, aquifers and water quality.")

    st.subheader("🏥 Health, Housing and Food")
    st.write("Community health, housing and food-related research.")

with col2:
    st.subheader("📡 Telecommunications")
    st.write("Broadband availability, connectivity and digital infrastructure.")

    st.subheader("🎓 Education")
    st.write("Educational attainment and community education indicators.")

    st.subheader("🚗 Transportation and Infrastructure")
    st.write("Transportation systems, accessibility and infrastructure.")

st.divider()

st.info(
    "Use the navigation menu on the left to explore "
    "individual student projects and interactive visualizations."
)

st.markdown("""
    <div style="
        text-align: center;
        color: gray;
        padding: 20px;">
        University of New Mexico<br>
        ENG 220 — Fall 2026<br>
        MEGAPROJECT 2026
    </div>
""", unsafe_allow_html=True)
