"""Public research dashboard for ENG 220 Team 05."""
import logging
import importlib.util
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st
# Load this team's modules without conflicting with other teams.
def load_local_module(name, filename):
    spec = importlib.util.spec_from_file_location(
        name, Path(__file__).resolve().parent / filename
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

analysis = load_local_module("team005_analysis", "analysis.py")
models = load_local_module("team005_models", "models.py")
load_and_clean = analysis.load_and_clean
assumptions = models.assumptions
staffing = models.staffing
local_match = models.local_match
match_balance = models.match_balance
financing = models.financing
waterline_scenarios = models.waterline_scenarios
planning_grant = models.planning_grant

TEAL = "#177E89"
GOLD = "#D59A44"
PAGES = ["Project overview", "Capital projects", "System deficiencies",
         "Agency assistance", "Utility finances", "Community comparisons",
         "Funding and policy", "Financial models", "Project milestones", "Research sources"]

def data():
    # These small CSVs are cheap to reload. Do not cache a snapshot across
    # deployments: changing a CSV or its columns must take effect on rerun.
    return load_and_clean()

def chart(fig, key):
    fig.update_layout(margin=dict(l=10,r=15,t=45,b=10), legend_title_text="",
                      font=dict(size=14), paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True, key=key)

def table(df, name):
    st.dataframe(df, hide_index=True, use_container_width=True)
    st.download_button("Download CSV", df.to_csv(index=False),
                       file_name=name+".csv", mime="text/csv", key="download_"+name)

def refs(t, *ids):
    with st.expander("Sources and original records", expanded=True):
        sources = t["sources"].set_index("source_id")
        for sid in dict.fromkeys(ids):
            r = sources.loc[sid]
            st.markdown(f"**{r.agency} — [{r.title}]({r.url})** ({r.record_date})")
            st.caption(r.scope_note)

def funding_chart(df, key, y="project"):
    if df.empty:
        st.info("Select at least one category to see the funding chart.")
        return
    names={"funded_to_date_usd":"Funded to date","not_yet_funded_usd":"Not yet funded"}
    long=df.rename(columns=names)
    fig=px.bar(long,x=list(names.values()),y=y,orientation="h",
               color_discrete_sequence=[TEAL,GOLD],labels={"value":"US dollars",y:""})
    fig.update_layout(barmode="stack",yaxis=dict(autorange="reversed"))
    fig.update_xaxes(tickprefix="$",tickformat="~s")
    chart(fig,key)

def roadmap():
    for title,owners,description in [
        ("Days 1–30: Gather and check records","Village, NMFA, NMED and USACE","Collect application and score histories, active awards, current match obligations, violations and La Loma status."),
        ("Days 31–60: Prepare projects for funding","Village, engineers and DFA","Update the project plans, estimated costs, engineering reports, permits and funding options."),
        ("Days 61–90: Apply and agree on next steps","Village and program agencies","Ask agencies to confirm eligibility in writing, submit applications that are ready, and agree on who will handle each project's next step and when.")
    ]:
        st.markdown(f"**{title}** — {owners}")
        st.write(description)

def desalination_section(t):
    st.header("Desalination facility funding")
    d=t["desalination"].set_index("record_id")
    s,j=d.loc["SWS-2025"],d.loc["J2445"]
    a,b,c=st.columns(3)
    a.metric("2025 design selection",f"${s.amount_usd:,.0f}")
    b.metric("J2445 appropriation",f"${j.amount_usd:,.0f}")
    c.metric("Estimated design output",f"{s.projected_gpd:,.0f} gal/day")
    st.write("The New Mexico Environment Department (NMED) and the Office of the State Engineer selected Cuba for desalination design through the 2025 Strategic Water Supply program. The estimated 518,000 gallons per day describes the planned facility, not water currently being produced. The Legislative Finance Committee (LFC) separately reports money appropriated for construction.")
    st.subheader("J2445 appropriation — as of June 2026")
    amounts=pd.DataFrame({"Appropriation":["J2445"],"Expended":[j.expended_usd],"Remaining":[j.balance_usd]})
    fig=px.bar(amounts,x=["Expended","Remaining"],y="Appropriation",orientation="h",color_discrete_sequence=[TEAL,GOLD],labels={"value":"US dollars","variable":"Financial status"})
    fig.update_xaxes(tickprefix="$",tickformat="~s")
    chart(fig,"j2445_balance")
    a,b,c=st.columns(3)
    a.metric("Expended",f"${j.expended_usd:,.0f}")
    b.metric("Remaining balance",f"${j.balance_usd:,.0f}")
    c.metric("Expended in last quarter",f"${j.last_quarter_expended_usd:,.0f}")
    st.write(f"The report shows that {j.expended_usd/j.amount_usd:.1%} of the appropriation had been spent. It gives the project a green rating and lists its phase as Other, while also noting that no substantive progress was reported during the quarter. The reversion date is {j.reversion_date}. Spending 75.3% of the money does not mean construction is 75.3% complete.")
