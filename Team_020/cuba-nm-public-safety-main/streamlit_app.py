import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots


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

crime_tab, demographics_tab, staffing_tab, results_tab = st.tabs([
    "Crime Analysis", "Demographics", "Police Staffing", "Results & Solutions"
])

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
with crime_tab:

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
