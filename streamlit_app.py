import streamlit as st
import toml
from pathlib import Path

# Main dashboard configuration
st.set_page_config(
    page_title="MEGAPROJECT 2026 | UNM",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Repository root
ROOT = Path(__file__).resolve().parent

# Load centralized navigation configuration
config = toml.load(
    ROOT / ".streamlit" / "pages_sections.toml"
)

# Build navigation with unique URL paths
navigation = {}
current_section = ""

for item in config["pages"]:

    if item.get("is_section", False):
        icon = item.get("icon", "")
        current_section = f"{icon} {item['name']}".strip()
        continue

    page_path = item["path"]
    page_name = item["name"]

    # Generate a unique URL from the full file path
    url_path = (
        Path(page_path)
        .with_suffix("")
        .as_posix()
        .replace("/", "-")
        .replace(" ", "-")
        .lower()
    )

    page = st.Page(
        page_path,
        title=page_name,
        icon=item.get("icon"),
        url_path=url_path,
        default=(page_path == "home.py")
    )

    navigation.setdefault(current_section, []).append(page)

# Initialize navigation
pg = st.navigation(navigation)

# Sidebar information
with st.sidebar:
    st.markdown("### MEGAPROJECT 2026")
    st.caption("University of New Mexico")
    st.caption("ENG 220 | Fall 2026")
    st.divider()

# Run selected application
pg.run()
