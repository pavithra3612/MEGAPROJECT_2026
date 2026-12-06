import streamlit as st
from st_pages import get_nav_from_toml

# Main dashboard configuration
st.set_page_config(
    page_title="MEGAPROJECT 2026 | UNM",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load centralized navigation
nav = get_nav_from_toml(
    ".streamlit/pages_sections.toml"
)

# Initialize navigation
pg = st.navigation(nav)

# Sidebar information
with st.sidebar:
    st.markdown("### MEGAPROJECT 2026")
    st.caption("University of New Mexico")
    st.caption("ENG 220 | Fall 2026")
    st.divider()

# Run selected student application
pg.run()
