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
        categoryarray=categories
    )
