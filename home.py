import streamlit as st
from pathlib import Path
from html import escape
import re
import toml


# ==================================================
# HTML RENDERING FUNCTION
# ==================================================

def render_html(content):
    cleaned = "\n".join(
        line.strip()
        for line in content.splitlines()
        if line.strip()
    )
    st.markdown(cleaned, unsafe_allow_html=True)


# ==================================================
# PROJECT CONFIGURATION
# ==================================================

ROOT = Path(__file__).resolve().parent
TOTAL_TEAMS = 23

GITHUB_URL = (
    "https://github.com/pavithra3612/MEGAPROJECT_2026"
)

uploaded_teams = sorted([
    folder.name
    for folder in ROOT.iterdir()
    if folder.is_dir()
    and re.fullmatch(r"Team_\d{3}", folder.name)
])

nav_file = ROOT / ".streamlit" / "pages_sections.toml"

registered_teams = set()
team_directory = []
current_section = "General"

if nav_file.exists():

    config = toml.load(nav_file)

    for item in config.get("pages", []):

        if item.get("is_section", False):
            current_section = item.get("name", "General")
            continue

        path = item.get("path", "")
        match = re.match(r"^(Team_\d{3})/", path)

        if match and (ROOT / path).is_file():

            registered_teams.add(match.group(1))

            team_directory.append({
                "team": match.group(1),
                "name": item.get("name", path),
                "section": current_section
            })


# ==================================================
# CUSTOM CSS
# ==================================================

render_html("""
<style>
.hero-banner {
    background: linear-gradient(135deg, #BA0C2F, #800020);
    padding: 45px 25px;
    border-radius: 15px;
    text-align: center;
    color: white;
    margin-bottom: 25px;
}

.hero-banner h1 {
    color: white !important;
    font-size: clamp(30px, 5vw, 52px);
    font-weight: 800;
    margin: 10px 0;
}

.hero-banner h2 {
    color: white !important;
    font-size: 30px;
    font-weight: 600;
}

.hero-banner h3 {
    color: white !important;
    font-weight: 500;
}

.hero-banner p {
    color: #F1F1F1 !important;
    font-size: 17px;
}

.domain-card {
    border: 1px solid rgba(128,128,128,0.30);
    border-left: 5px solid #BA0C2F;
    border-radius: 10px;
    padding: 22px;
    margin-bottom: 16px;
    min-height: 160px;
}

.domain-card h3 {
    font-size: 20px;
    margin-top: 0;
}

 .compact-professor { text-align:center; padding:8px; }
.compact-professor h3 { color:#BA0C2F !important; font-size:24px !important; margin:4px 0 !important; padding:0 !important; }
.compact-ta { border:1px solid rgba(128,128,128,.25); border-top:3px solid #BA0C2F; border-radius:8px; padding:12px 8px; text-align:center; }
.compact-ta h4 { font-size:17px !important; margin:4px 0 !important; padding:0 !important; }
.compact-role { font-size:12px; color:gray; margin:4px 0; }
.method-card {
    border: 1px solid rgba(128,128,128,0.30);
    border-top: 4px solid #BA0C2F;
    border-radius: 10px;
    padding: 20px;
    min-height: 250px;
    margin-bottom: 15px;
}

.method-card h3 {
    font-size: 19px;
}

.project-footer {
    background: linear-gradient(135deg, #BA0C2F, #800020);
    color: white;
    text-align: center;
    padding: 30px;
    border-radius: 12px;
    margin-top: 30px;
}

.project-footer h3,
.project-footer p {
    color: white !important;
}
</style>
""")


# ==================================================
# UNIVERSITY BANNER
# ==================================================

render_html("""
<div class="hero-banner">
<h3>THE UNIVERSITY OF NEW MEXICO</h3>
<h1>Cuba, New Mexico</h1>
<h2>Community Digital Twin</h2>
<p>Integrated Research and Visualization Dashboard</p>
<p>ENG 220 | Fall 2026</p>
</div>
""")


# ==================================================
# PROJECT INTRODUCTION
# ==================================================

st.header("About the Project")

st.markdown("""
The Community Digital Twin is an interdisciplinary
research and visualization initiative developed as
part of ENG 220 at the University of New Mexico.

The project brings together student research, engineering
analysis, data-driven insights and interactive visualizations
to explore the infrastructure, environmental resources and
socioeconomic conditions of Cuba, New Mexico, and surrounding
communities.

Through collaborative research and systems thinking,
the dashboard aims to provide a comprehensive understanding
of interconnected community challenges and opportunities
for sustainable development.
""")


# ==================================================
# PROJECT STATISTICS
# ==================================================

col1, col2, col3, col4 = st.columns(4)

col1.metric("Student Teams", TOTAL_TEAMS)
col2.metric("Uploaded Teams", len(uploaded_teams))
col3.metric("Registered Teams", len(registered_teams))
col4.metric("Research Domains", 7)

st.progress(
    min(len(registered_teams) / TOTAL_TEAMS, 1.0)
)

st.caption(
    f"{len(registered_teams)} of {TOTAL_TEAMS} "
    "student teams registered in the dashboard."
)

st.divider()


# ==================================================
# RESEARCH DOMAINS
# ==================================================

st.header("Explore Research Domains")

st.write("""
The project integrates seven interconnected research
domains to examine community development through
a multidisciplinary engineering perspective.
""")

domains = [
    (
        "🏛️ Governance and Public Safety",
        "Governance, corruption, institutional accountability "
        "and community public safety."
    ),
    (
        "⚡ Energy and Electricity",
        "Energy systems, electricity reliability, renewable "
        "energy, solar power and microgrids."
    ),
    (
        "💧 Water Resources",
        "Drinking water, groundwater, aquifers, water quality "
        "and sustainable water management."
    ),
    (
        "🏥 Health, Housing and Food",
        "Healthcare accessibility, housing conditions, "
        "agriculture, nutrition and food insecurity."
    ),
    (
        "📡 Telecommunications",
        "Broadband availability, connectivity, digital "
        "accessibility and communication infrastructure."
    ),
    (
        "🎓 Education",
        "Educational attainment, learning opportunities "
        "and community education indicators."
    ),
    (
        "🚗 Transportation and Infrastructure",
        "Transportation systems, mobility, commute patterns, "
        "accessibility and community infrastructure."
    )
]

for i in range(0, len(domains), 2):

    columns = st.columns(2)

    for j, (title, description) in enumerate(
        domains[i:i + 2]
    ):

        with columns[j]:

            render_html(f"""
            <div class="domain-card">
            <h3>{escape(title)}</h3>
            <p>{escape(description)}</p>
            </div>
            """)

st.divider()


# ==================================================
# FACULTY AND TEACHING ASSISTANTS
# ==================================================

render_html("""
<div style="text-align:center;">
<h2 style="font-size:24px; padding:0; margin:0;">Faculty &amp; Teaching Assistants</h2>
</div>
<div class="compact-professor">
<div class="compact-role">COURSE INSTRUCTOR</div>
<h3>Dr. Ramiro Jordan</h3>
<div style="font-size:14px;">Professor | University of New Mexico</div>
</div>
<div style="text-align:center; font-size:17px; font-weight:600;">Teaching Assistants</div>
""")

teaching_assistants = [
    "Pavithra Ravipati",
    "Nitheesha Racha",
    "Oreoluwa Sanya"
]

for column, name in zip(st.columns(3), teaching_assistants):
    with column:
        render_html(f"""
        <div class="compact-ta">
        <h4>{escape(name)}</h4>
        <div class="compact-role">Teaching Assistant</div>
        </div>
        """)

render_html("""
<div style="text-align:center; font-size:12px; color:gray;">ENG 220 | Fall 2026</div>
""")

st.divider()


# ==================================================
# PROJECT OBJECTIVES
# ==================================================

st.header("Project Objectives")

st.markdown("""
- Understand the interconnected challenges facing Cuba,
  New Mexico, and surrounding communities.

- Apply engineering principles and systems thinking
  to real-world community problems.

- Collect, analyze and visualize relevant environmental
  and socioeconomic data.

- Promote sustainable development, accessibility and
  community resilience.

- Integrate multidisciplinary student research into
  a unified digital platform.

- Support evidence-based decision-making through
  accessible data visualizations.
""")

st.divider()


# ==================================================
# STUDENT TEAM DIRECTORY
# ==================================================

st.header("Student Team Directory")

st.write("""
Explore the individual research projects developed
by ENG 220 student teams.
""")

sections = {}

for item in team_directory:

    sections.setdefault(
        item["section"], []
    ).append(item)

if sections:

    for section, items in sections.items():

        with st.expander(
            f"{section} — {len(items)} project pages"
        ):

            for item in items:

                st.markdown(
                    f"- **{item['name']}**"
                )

else:

    st.caption(
        "Explore the registered student projects "
        "using the sidebar navigation."
    )

st.info(
    "Use the navigation menu on the left to explore "
    "individual student projects and interactive visualizations."
)

st.divider()


# ==================================================
# RESEARCH METHODOLOGY
# ==================================================

st.header("Research Methodology")

methodology = [
    (
        "01",
        "Data Collection",
        "Gather information from relevant public datasets, "
        "government agencies and research sources."
    ),
    (
        "02",
        "Data Analysis",
        "Process and evaluate data using engineering, "
        "statistical and computational methods."
    ),
    (
        "03",
        "Visualization",
        "Develop interactive charts, maps, dashboards "
        "and analytical models."
    ),
    (
        "04",
        "System Integration",
        "Combine individual student applications into "
        "a centralized research dashboard."
    )
]

method_columns = st.columns(4)

for column, (number, title, description) in zip(
    method_columns, methodology
):

    with column:

        render_html(f"""
        <div class="method-card">
        <h2 style="color:#BA0C2F;">{number}</h2>
        <h3>{escape(title)}</h3>
        <p>{escape(description)}</p>
        </div>
        """)

st.divider()


# ==================================================
# ACKNOWLEDGMENTS
# ==================================================

st.header("Acknowledgments")

st.markdown("""
The Community Digital Twin project recognizes the
contributions of all ENG 220 student teams, the
course instructor, teaching assistants and the
University of New Mexico.

This dashboard reflects the collaborative efforts of
students exploring community challenges through
engineering, research, sustainability and technology.
""")

st.caption(
    "Individual student applications may contain "
    "preliminary findings, research assumptions and "
    "hypothetical models. Refer to each team's methodology "
    "and original data sources."
)

st.divider()


# ==================================================
# PROJECT RESOURCES
# ==================================================

st.header("Project Resources")

col1, col2 = st.columns(2)

with col1:

    st.link_button(
        "View GitHub Repository",
        GITHUB_URL,
        use_container_width=True
    )

with col2:

    st.link_button(
        "University of New Mexico",
        "https://www.unm.edu/",
        use_container_width=True
    )


# ==================================================
# QR CODE
# ==================================================

st.divider()

render_html("""
<div style="text-align:center;">
<h3 style="font-size:22px;">Scan to Explore</h3>
<p>Access the Community Digital Twin using the QR code below.</p>
</div>
""")

qr_path = ROOT / "2026-dashboard-qr-code.webp.png"

if qr_path.is_file():
    import base64
    qr_data = base64.b64encode(qr_path.read_bytes()).decode("ascii")
    render_html(f"""
    <div style="text-align:center; padding:8px;">
    <img src="data:image/webp;base64,{qr_data}" alt="Community Digital Twin QR code" style="width:180px; max-width:100%; height:auto; background:white; padding:8px; box-sizing:content-box;">
    </div>
    """)
else:
    st.warning("QR code image not found.")


# ==================================================
# FOOTER
# ==================================================

render_html("""
<div class="project-footer">
<h3>THE UNIVERSITY OF NEW MEXICO</h3>
<p>Cuba, New Mexico — Community Digital Twin</p>
<p>ENG 220 | Fall 2026</p>
<p>Engineering • Research • Sustainability • Community</p>
</div>
""")
