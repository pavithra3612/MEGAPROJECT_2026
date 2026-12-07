import streamlit as st
from pathlib import Path
import re
import toml

# ==================================================
# PROJECT CONFIGURATION
# ==================================================

ROOT = Path(__file__).resolve().parent
TOTAL_TEAMS = 23

GITHUB_URL = (
    "https://github.com/pavithra3612/MEGAPROJECT_2026"
)

# Automatically identify uploaded teams
uploaded_teams = sorted([
    folder.name
    for folder in ROOT.iterdir()
    if folder.is_dir()
    and re.fullmatch(r"Team_\d{3}", folder.name)
])

# Read centralized navigation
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
        match = re.match(r"(Team_\d{3})/", path)

        if match and (ROOT / path).is_file():

            registered_teams.add(match.group(1))

            team_directory.append({
                "team": match.group(1),
                "name": item.get("name", path),
                "section": current_section
            })

# ==================================================
# CUSTOM DESIGN
# ==================================================

st.markdown("""
<style>

.hero-banner {
    background: linear-gradient(
        135deg, #BA0C2F, #800020
    );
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

.hero-banner h3 {
    color: white !important;
    font-weight: 500;
}

.hero-banner p {
    color: #F1F1F1;
    font-size: 17px;
}

.domain-card {
    border: 1px solid rgba(128,128,128,0.30);
    border-left: 5px solid #BA0C2F;
    border-radius: 10px;
    padding: 22px;
    margin-bottom: 16px;
    min-height: 145px;
}

.domain-card h3 {
    font-size: 20px;
    margin-top: 0;
}

.faculty-card {
    border: 1px solid rgba(128,128,128,0.30);
    border-top: 5px solid #BA0C2F;
    border-radius: 12px;
    padding: 25px 12px;
    text-align: center;
    margin-bottom: 15px;
    min-height: 150px;
}

.faculty-card h3 {
    margin: 8px 0;
}

.role-label {
    color: #888888;
    font-size: 13px;
    letter-spacing: 1px;
    font-weight: 600;
}

.professor-card {
    border: 1px solid rgba(128,128,128,0.30);
    border-top: 5px solid #BA0C2F;
    border-radius: 12px;
    text-align: center;
    padding: 30px;
    margin-bottom: 20px;
}

.project-footer {
    background-color: #BA0C2F;
    color: white;
    text-align: center;
    padding: 25px;
    border-radius: 10px;
    margin-top: 30px;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# UNIVERSITY BANNER
# ==================================================

st.markdown("""
<div class="hero-banner">

    <h3>THE UNIVERSITY OF NEW MEXICO</h3>

    <h1>MEGAPROJECT 2026</h1>

    <h3>Cuba, New Mexico — Community Digital Twin</h3>

    <p>
        Integrated Research and Visualization Dashboard
    </p>

    <p>
        ENG 220 | Fall 2026
    </p>

</div>
""", unsafe_allow_html=True)

# ==================================================
# PROJECT INTRODUCTION
# ==================================================

st.header("Welcome to MEGAPROJECT 2026")

st.markdown("""
MEGAPROJECT 2026 is an interdisciplinary research
and visualization initiative developed as part of
ENG 220 at the University of New Mexico.

The project brings together student research,
engineering analysis, data-driven insights and
interactive visualizations to explore the
infrastructure, environmental resources and
socioeconomic conditions of Cuba, New Mexico,
and surrounding communities.

Through collaborative research and systems thinking,
the dashboard aims to provide a comprehensive
understanding of interconnected community challenges
and opportunities for sustainable development.
""")

# ==================================================
# PROJECT STATISTICS
# ==================================================

col1, col2, col3, col4 = st.columns(4)

col1.metric("Student Teams", TOTAL_TEAMS)

col2.metric(
    "Uploaded Teams",
    len(uploaded_teams)
)

col3.metric(
    "Registered Teams",
    len(registered_teams)
)

col4.metric("Research Domains", 7)

st.progress(
    min(len(registered_teams) / TOTAL_TEAMS, 1.0)
)

st.caption(
    f"{len(registered_teams)} of {TOTAL_TEAMS} "
    "student teams registered in the dashboard. "
    "Registration does not imply completed research validation."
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
        "Governance, corruption, institutional "
        "accountability and community public safety."
    ),
    (
        "⚡ Energy and Electricity",
        "Energy systems, electricity reliability, "
        "renewable energy, solar power and microgrids."
    ),
    (
        "💧 Water Resources",
        "Drinking water, groundwater, aquifers, "
        "water quality and sustainable water management."
    ),
    (
        "🏥 Health, Housing and Food",
        "Healthcare accessibility, housing conditions, "
        "agriculture, nutrition and food insecurity."
    ),
    (
        "📡 Telecommunications",
        "Broadband availability, connectivity, "
        "digital accessibility and communication infrastructure."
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

            st.markdown(f"""
            <div class="domain-card">
                <h3>{title}</h3>
                <p>{description}</p>
            </div>
            """, unsafe_allow_html=True)

st.divider()

# ==================================================
# FACULTY AND TEACHING ASSISTANTS
# ==================================================

st.markdown("""
<h2 style="text-align:center;">
    Faculty & Teaching Assistants
</h2>

<p style="text-align:center;">
    Academic guidance, mentorship and project coordination
</p>
""", unsafe_allow_html=True)

left, center, right = st.columns([1, 2, 1])

with center:

    st.markdown("""
    <div class="professor-card">

        <div style="font-size:40px;">🎓</div>

        <div class="role-label">
            COURSE INSTRUCTOR
        </div>

        <h2>Dr. Ramiro Jordan</h2>

        <p>Professor</p>

        <p>University of New Mexico</p>

    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<h3 style="text-align:center;">
    Teaching Assistants
</h3>
""", unsafe_allow_html=True)

teaching_assistants = [
    "Pavithra Ravipati",
    "Nitheesha Racha",
    "Oreoluwa Sanya"
]

ta_columns = st.columns(3)

for column, name in zip(
    ta_columns, teaching_assistants
):

    with column:

        st.markdown(f"""
        <div class="faculty-card">

            <div style="font-size:30px;">👤</div>

            <h3>{name}</h3>

            <div class="role-label">
                TEACHING ASSISTANT
            </div>

            <p>ENG 220 | Fall 2026</p>

        </div>
        """, unsafe_allow_html=True)

st.divider()

# ==================================================
# PROJECT OBJECTIVES
# ==================================================

st.header("Project Objectives")

st.markdown("""
- Understand the interconnected challenges facing
  Cuba, New Mexico, and surrounding communities.

- Apply engineering principles and systems thinking
  to real-world community problems.

- Collect, analyze and visualize relevant
  environmental and socioeconomic data.

- Promote sustainable development, accessibility
  and community resilience.

- Integrate multidisciplinary student research
  into a unified digital platform.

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

for section, items in sections.items():

    with st.expander(
        f"{section} — {len(items)} project pages"
    ):

        for item in items:

            st.markdown(
                f"- **{item['name']}**"
            )

st.info(
    "Use the navigation menu on the left to open "
    "individual student projects and interactive "
    "visualizations."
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
        "Gather information from relevant public "
        "datasets, government agencies and research sources."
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
        "Combine individual student applications "
        "into a centralized research dashboard."
    )
]

method_columns = st.columns(4)

for column, (number, title, description) in zip(
    method_columns, methodology
):

    with column:

        st.markdown(f"""
        <div class="domain-card">

            <h2 style="color:#BA0C2F;">
                {number}
            </h2>

            <h3>{title}</h3>

            <p>{description}</p>

        </div>
        """, unsafe_allow_html=True)

st.divider()

# ==================================================
# ACKNOWLEDGMENTS
# ==================================================

st.header("Acknowledgments")

st.markdown("""
MEGAPROJECT 2026 recognizes the contributions
of all ENG 220 student teams, the course instructor,
teaching assistants and the University of New Mexico.

This dashboard reflects the collaborative efforts
of students exploring community challenges through
engineering, research, sustainability and technology.
""")

st.caption(
    "Individual student applications may contain "
    "preliminary findings, research assumptions and "
    "hypothetical models. Refer to each team's "
    "methodology and original data sources."
)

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
# FOOTER
# ==================================================

st.markdown("""
<div class="project-footer">

    <h3 style="color:white;">
        THE UNIVERSITY OF NEW MEXICO
    </h3>

    <p>
        ENG 220 | Fall 2026
    </p>

    <p>
        MEGAPROJECT 2026
    </p>

    <p>
        Engineering • Research • Sustainability • Community
    </p>

</div>
""", unsafe_allow_html=True)
