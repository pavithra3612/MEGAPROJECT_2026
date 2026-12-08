import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Dashboard settings
st.set_page_config(
    page_title="Cuba, NM Public Safety Dashboard",
    page_icon="📊",
    layout="wide"
)

# Original MATLAB colors
CREAM = "#F7F2ED"
RED = "#C7402B"
NAVY = "#243B54"
GREEN = "#2E6B4F"
GOLD = "#D4A117"
DARK = "#1A2433"

COLORS = [RED, NAVY, GREEN]

# Dashboard title
st.title("Cuba, NM Public Safety Dashboard")
st.caption("Crime Analysis, Population Profile, Police Staffing and Recommended Solutions")

# Sidebar navigation
st.sidebar.title("Dashboard Navigation")

page = st.sidebar.radio(
    "Select a graph",
    [
        "All Graphs",
        "Violent Crime Rate Comparison",
        "Crime Rates Relative to National Average",
        "Population Profile",
        "Police Staffing Ratio",
        "Project Results Summary",
        "Solution Priority Ranking"
    ]
)

# Apply consistent formatting to all graphs
def format_graph(fig, title, height=450):

    fig.update_layout(
        title=dict(
            text=title,
            x=0.5,
            font=dict(size=21, color=NAVY)
        ),
        paper_bgcolor=CREAM,
        plot_bgcolor=CREAM,
        font=dict(color=DARK, size=13),
        height=height,
        showlegend=False,
        margin=dict(l=30, r=40, t=80, b=60),
        bargap=0.45
    )

    fig.update_xaxes(
        gridcolor="#D9D4CE",
        zeroline=False
    )

    fig.update_yaxes(
        gridcolor="#D9D4CE",
        zeroline=False
    )

    return fig


# Display graph with PNG download option
def show_graph(fig):

    st.plotly_chart(
        fig,
        use_container_width=True,
        theme=None,
        config={
            "displaylogo": False,
            "toImageButtonOptions": {
                "format": "png",
                "height": 700,
                "width": 1200,
                "scale": 2
            }
        }
    )


# CHART 1 - VCRC
if page in ["All Graphs", "Violent Crime Rate Comparison"]:

    categories = ["Cuba, NM", "New Mexico", "United States"]
    values = [927, 717, 359]

    fig = go.Figure(go.Bar(
        x=categories,
        y=values,
        marker_color=COLORS,
        text=values,
        textposition="outside",
        width=0.55,
        hovertemplate="%{x}: %{y} per 100,000 residents<extra></extra>"
    ))

    fig.update_yaxes(
        title_text="Violent Crime Rate (per 100,000 residents)",
        range=[0, 1100]
    )

    fig.update_xaxes(
        categoryorder="array",
        categoryarray=categories
    )

    format_graph(fig, "Violent Crime Rate Comparison")
    show_graph(fig)


# CHART 2 - CRRTNA
if page in ["All Graphs", "Crime Rates Relative to National Average"]:

    labels = [
        "Total Crime vs National",
        "Violent Crime vs National",
        "Property Crime vs National"
    ]

    pct_above = [112, 158, 102]

    fig = go.Figure(go.Bar(
        x=pct_above,
        y=labels,
        orientation="h",
        marker_color=[RED, RED, GOLD],
        text=["+112%", "+158%", "+102%"],
        textposition="outside",
        width=0.55,
        hovertemplate="%{y}: +%{x}%<extra></extra>"
    ))

    fig.update_xaxes(
        title_text="Percent Higher than National Average",
        range=[0, 200],
        ticksuffix="%"
    )

    fig.update_yaxes(autorange="reversed")

    format_graph(fig, "Cuba, NM Crime Rates Relative to U.S. Average")
    show_graph(fig)


# CHART 3 - PP
if page in ["All Graphs", "Population Profile"]:

    fig = make_subplots(
        rows=1,
        cols=3,
        subplot_titles=[
            "Population",
            "Median Age",
            "Poverty Rate"
        ],
        horizontal_spacing=0.12
    )

    # Population
    fig.add_trace(
        go.Bar(
            x=["Cuba"],
            y=[462],
            marker_color=NAVY,
            text=["462"],
            textposition="outside",
            width=0.45
        ),
        row=1,
        col=1
    )

    # Median age
    fig.add_trace(
        go.Bar(
            x=["Cuba", "New Mexico", "U.S."],
            y=[33.6, 39.4, 38.9],
            marker_color=COLORS,
            text=["33.6", "39.4", "38.9"],
            textposition="outside",
            width=0.55
        ),
        row=1,
        col=2
    )

    # Poverty rate
    fig.add_trace(
        go.Bar(
            x=["Cuba", "New Mexico", "U.S."],
            y=[22.5, 17.8, 12.5],
            marker_color=COLORS,
            text=["22.5%", "17.8%", "12.5%"],
            textposition="outside",
            width=0.55
        ),
        row=1,
        col=3
    )

    fig.update_yaxes(
        title_text="Residents",
        range=[0, 600],
        row=1,
        col=1
    )

    fig.update_yaxes(
        title_text="Years",
        range=[0, 50],
        row=1,
        col=2
    )

    fig.update_yaxes(
        title_text="Percent",
        range=[0, 30],
        ticksuffix="%",
        row=1,
        col=3
    )

    format_graph(fig, "Population Profile - Cuba, NM (ACS Estimates)")
    show_graph(fig)


# CHART 4 - PSR
if page in ["All Graphs", "Police Staffing Ratio"]:

    categories = [
        "Cuba, NM",
        "New Mexico Average",
        "U.S. Average"
    ]

    values = [8.0, 4.4, 3.3]

    fig = go.Figure(go.Bar(
        x=categories,
        y=values,
        marker_color=COLORS,
        text=["8.0", "4.4", "3.3"],
        textposition="outside",
        width=0.5
    ))

    fig.update_yaxes(
        title_text="Law Enforcement Employees per 1,000 Residents",
        range=[0, 10]
    )

    format_graph(fig, "Police Staffing Ratio Comparison")
    show_graph(fig)


# CHART 5 - PRS
if page in ["All Graphs", "Project Results Summary"]:

    categories = [
        "Crime Sources",
        "Population Metrics",
        "Charts Generated",
        "Solutions Proposed",
        "Research Pillars"
    ]

    values = [3, 4, 5, 5, 3]

    fig = go.Figure(go.Bar(
        x=categories,
        y=values,
        marker_color=[RED, NAVY, GOLD, GREEN, DARK],
        text=values,
        textposition="outside",
        width=0.6
    ))

    fig.update_yaxes(
        title_text="Count",
        range=[0, 7],
        dtick=1
    )

    format_graph(fig, "Project Results and Deliverables Summary")
    show_graph(fig)


# CHART 6 - SPR
if page in ["All Graphs", "Solution Priority Ranking"]:

    solutions = [
        "Place-based prevention",
        "PD-Court information flow",
        "Community violence interruption",
        "Public safety dashboard",
        "Sustain community contact"
    ]

    priority = [5, 4, 4, 3, 5]

    fig = go.Figure(go.Bar(
        x=priority,
        y=solutions,
        orientation="h",
        marker_color=[RED, NAVY, GREEN, GOLD, RED],
        text=priority,
        textposition="outside",
        width=0.55
    ))

    fig.update_xaxes(
        title_text="Priority / Feasibility Score (1-5)",
        range=[0, 6],
        dtick=1
    )

    fig.update_yaxes(autorange="reversed")

    format_graph(fig, "Recommended Solutions - Priority Ranking")
    show_graph(fig)


# Dashboard footer
st.divider()
st.caption("Cuba, New Mexico | Public Safety Research Project")
