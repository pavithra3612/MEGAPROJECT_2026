import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# Original Team 8 research data
population_2020 = 628
households_2020 = 290
area_m2 = 8454917
farms = 709
land_in_farms = 881954
average_farm_size = 1244
cropland = 15945
irrigated = 6599

land = pd.DataFrame({
    "Land Type": [
        "Cropland", "Pastureland",
        "Woodland", "Other Land"
    ],
    "Acres": [15945, 820528, 29085, 16396]
})

livestock = pd.DataFrame({
    "Animal": [
        "Cattle", "Sheep", "Goats", "Hogs",
        "Horses", "Layers", "Broilers",
        "Pullets", "Turkeys"
    ],
    "Count": [
        12978, 866, 353, 82,
        1357, 2596, 62, 91, 118
    ]
})

sales = pd.DataFrame({
    "Category": ["Crop Sales", "Livestock Sales"],
    "USD": [5561000, 3676000]
})

st.title("Food & Agriculture Systems Dashboard")
st.subheader("Team 08 | Cuba, New Mexico")
st.caption("University of New Mexico | ENG 220 | Fall 2026")

st.info(
    "Cuba-specific demographic information comes from Census. "
    "Agricultural statistics represent Sandoval County. "
    "Food production, consumption, yield, allocation and water "
    "calculations are hypothetical engineering scenarios, "
    "not measured Cuba-specific statistics."
)

# Shared model defaults
defaults = {
    "t8_population": 628,
    "t8_food_mass": 1.50,
    "t8_calories": 2000,
    "t8_yield": 100,
    "t8_water": 100,
    "t8_allocation": 1.0
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

def reset_model():
    for key, value in defaults.items():
        st.session_state[key] = value

st.button(
    "Reset model to defaults",
    on_click=reset_model,
    key="t8_reset"
)

with st.expander("Food System and Scenario Controls"):
    c1, c2, c3 = st.columns(3)

    with c1:
        population = st.number_input(
            "Population",
            min_value=1,
            key="t8_population"
        )

        food_mass = st.number_input(
            "Food mass (kg/person/day)",
            min_value=0.1,
            max_value=10.0,
            step=0.1,
            key="t8_food_mass"
        )

    with c2:
        calories = st.number_input(
            "Calories (kcal/person/day)",
            min_value=1,
            key="t8_calories"
        )

        yield_percent = st.slider(
            "Crop yield (% of baseline)",
            25, 175,
            key="t8_yield"
        )

    with c3:
        water_efficiency = st.slider(
            "Water efficiency (%)",
            50, 150,
            key="t8_water"
        )

        allocation = st.slider(
            "Local cropland allocation (%)",
            0.1, 10.0,
            step=0.1,
            key="t8_allocation"
        )

# Original MATLAB model equations
yield_factor = yield_percent / 100
modeled_land = cropland * allocation / 100
base_yield = 2150
calories_per_kg = 1800

annual_demand = population * food_mass * 365
annual_calorie_demand = population * calories * 365

production = modeled_land * base_yield * yield_factor
scenario_calories = production * calories_per_kg

food_coverage = production / annual_demand * 100
calorie_coverage = (
    scenario_calories / annual_calorie_demand * 100
)

water_factor = 2.0 / (water_efficiency / 100)

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Overview",
    "Agriculture",
    "Food System",
    "Scenarios",
    "Data & Sources"
])

# TAB 1: OVERVIEW
with tab1:
    st.header("System Overview")

    cols = st.columns(5)
    cols[0].metric("Cuba Population", "628")
    cols[1].metric("County Farms", "709")
    cols[2].metric("Irrigated Acres", "6,599")
    cols[3].metric("Agricultural Sales", "$9.24M")
    cols[4].metric("Land in Farms", "881,954")

    st.caption(
        "Population: 2020 Census. "
        "Agricultural statistics: USDA/NASS 2022."
    )

    c1, c2 = st.columns(2)

    with c1:
        fig = px.pie(
            land,
            names="Land Type",
            values="Acres",
            title="Sandoval County Land Use",
            hole=0.4
        )
        st.plotly_chart(
            fig, use_container_width=True,
            key="t8_overview_land"
        )

    with c2:
        fig = px.pie(
            sales,
            names="Category",
            values="USD",
            title="Agricultural Sales",
            hole=0.4
        )
        st.plotly_chart(
            fig, use_container_width=True,
            key="t8_overview_sales"
        )

    st.write(
        "Cuba-specific demographic and geographic information "
        "is separated from Sandoval County agricultural statistics. "
        "Food-system calculations represent engineering scenarios."
    )

# TAB 2: AGRICULTURE
with tab2:
    st.header("Sandoval County Agriculture")

    c1, c2 = st.columns(2)

    with c1:
        fig = px.bar(
            land,
            x="Land Type",
            y="Acres",
            color="Land Type",
            title="Agricultural Land"
        )
        st.plotly_chart(
            fig, use_container_width=True,
            key="t8_ag_land"
        )

    with c2:
        fig = px.bar(
            livestock,
            x="Animal",
            y="Count",
            color="Animal",
            title="Livestock Inventory"
        )
        st.plotly_chart(
            fig, use_container_width=True,
            key="t8_livestock"
        )

    st.subheader("Agricultural Statistics")

    agriculture = pd.DataFrame([
        ["Farms", 709, "farms"],
        ["Land in farms", 881954, "acres"],
        ["Average farm size", 1244, "acres"],
        ["Cropland", 15945, "acres"],
        ["Pastureland", 820528, "acres"],
        ["Woodland", 29085, "acres"],
        ["Other land", 16396, "acres"],
        ["Irrigated land", 6599, "acres"],
        ["Total sales", 9237000, "USD"],
        ["Crop sales", 5561000, "USD"],
        ["Livestock sales", 3676000, "USD"],
        ["Government payments", 1240000, "USD"],
        ["Farm-related income", 828000, "USD"],
        ["Production expenses", 15227000, "USD"],
        ["Net cash farm income", -3921000, "USD"],
        ["Producers", 1188, "people"]
    ], columns=["Metric", "Value", "Unit"])

    agriculture["Source"] = "USDA/NASS 2022"

    st.dataframe(
        agriculture,
        use_container_width=True,
        hide_index=True
    )

# TAB 3: FOOD SYSTEM
with tab3:
    st.header("Food System Model")
    st.caption(
        "Adjust the model controls above. "
        "All outputs are hypothetical scenarios."
    )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Annual Food Demand",
        f"{annual_demand:,.0f} kg"
    )

    c2.metric(
        "Scenario Production",
        f"{production:,.0f} kg"
    )

    c3.metric(
        "Food Demand Coverage",
        f"{food_coverage:.1f}%"
    )

    c1, c2 = st.columns(2)

    with c1:
        fig = go.Figure(go.Bar(
            x=["Demand", "Scenario"],
            y=[annual_demand, production],
            marker_color=["#2878B5", "#2CA58D"]
        ))

        fig.update_layout(
            title=f"Food Mass | {food_coverage:.1f}% Coverage",
            yaxis_title="kg/year"
        )

        st.plotly_chart(
            fig, use_container_width=True,
            key="t8_food_mass_chart"
        )

    with c2:
        fig = go.Figure(go.Bar(
            x=["Demand", "Scenario"],
            y=[annual_calorie_demand, scenario_calories],
            marker_color=["#2878B5", "#2CA58D"]
        ))

        fig.update_layout(
            title=f"Food Energy | {calorie_coverage:.1f}% Coverage",
            yaxis_title="kcal/year"
        )

        st.plotly_chart(
            fig, use_container_width=True,
            key="t8_food_energy_chart"
        )

# TAB 4: SCENARIOS
with tab4:
    st.header("Scenario and Sensitivity Analysis")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Modeled Land",
        f"{modeled_land:,.1f} acres"
    )

    c2.metric(
        "Adjusted Water Factor",
        f"{water_factor:.2f}x"
    )

    c3.metric(
        "Current Food Coverage",
        f"{food_coverage:.1f}%"
    )

    yield_range = np.linspace(0.25, 1.75, 100)

    production_range = (
        modeled_land * base_yield * yield_range
    )

    coverage_range = (
        production_range / annual_demand * 100
    )

    population_range = np.linspace(300, 1500, 100)

    population_coverage = (
        production /
        (population_range * food_mass * 365) * 100
    )

    c1, c2 = st.columns(2)

    with c1:
        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=yield_range * 100,
            y=coverage_range,
            mode="lines",
            name="Yield sensitivity"
        ))

        fig.add_trace(go.Scatter(
            x=[yield_percent],
            y=[food_coverage],
            mode="markers",
            marker=dict(size=12),
            name="Current scenario"
        ))

        fig.add_hline(
            y=100,
            line_dash="dash",
            annotation_text="100% coverage"
        )

        fig.update_layout(
            title="Yield Sensitivity",
            xaxis_title="Yield Relative to Baseline (%)",
            yaxis_title="Demand Covered (%)"
        )

        st.plotly_chart(
            fig, use_container_width=True,
            key="t8_yield_sensitivity"
        )

    with c2:
        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=population_range,
            y=population_coverage,
            mode="lines",
            name="Population sensitivity"
        ))

        fig.add_trace(go.Scatter(
            x=[population],
            y=[food_coverage],
            mode="markers",
            marker=dict(size=12),
            name="Current scenario"
        ))

        fig.add_hline(
            y=100,
            line_dash="dash",
            annotation_text="100% coverage"
        )

        fig.update_layout(
            title="Population Sensitivity",
            xaxis_title="Population",
            yaxis_title="Demand Covered (%)"
        )

        st.plotly_chart(
            fig, use_container_width=True,
            key="t8_population_sensitivity"
        )

    st.warning(
        "These scenarios do not establish actual food production "
        "capacity or measured irrigation requirements in Cuba."
    )

# TAB 5: DATA AND SOURCES
with tab5:
    st.header("Data and Sources")

    st.subheader("Cuba Demographic and Geographic Data")

    demographics = pd.DataFrame({
        "Metric": [
            "Population (2020)",
            "Households (2020)",
            "Area (square meters)",
            "Latitude",
            "Longitude",
            "County"
        ],
        "Value": [
            "628",
            "290",
            "8,454,917",
            "36.014583",
            "-106.968011",
            "Sandoval County"
        ]
    })

    st.dataframe(
        demographics,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Model Reference Parameters")

    parameters = pd.DataFrame({
        "Parameter": [
            "Food mass per person per day",
            "Calories per person per day",
            "Reference irrigation factor",
            "Local allocation",
            "Crop yield factor",
            "Reference crop yield",
            "Calorie conversion"
        ],
        "Default": [
            "1.50 kg",
            "2,000 kcal",
            "2.0",
            "1%",
            "100%",
            "2,150 kg/acre",
            "1,800 kcal/kg"
        ]
    })

    st.dataframe(
        parameters,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Original Data Sources")

    st.markdown("""
    - [U.S. Census Bureau](https://www.census.gov/)
    - [Census TIGERweb](https://tigerweb.geo.census.gov/)
    - [USDA Census of Agriculture](https://www.nass.usda.gov/AgCensus/)
    """)

    st.info(
        "Original research: ENG 220 Team 08. "
        "Streamlit adaptation of the original MATLAB dashboard "
        "ENG220_food.m."
    )

st.divider()
st.caption(
    "MEGAPROJECT 2026 | Team 08 | "
    "Food & Agriculture Systems"
)
