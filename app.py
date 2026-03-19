import plotly.express as px
import streamlit as st

from sample_data import build_initiative_table, build_process_map_rows, build_solution_register


st.set_page_config(page_title="Commercial Digital Workflow Hub", layout="wide")

st.title("Commercial Digital Workflow Hub")
st.caption("POC for process mapping, initiative tracking, and privacy-aware digital workflow support.")

initiatives = build_initiative_table()
process_rows = build_process_map_rows(initiatives)
solution_register = build_solution_register(initiatives)

col1, col2, col3 = st.columns(3)
col1.metric("Initiatives", len(initiatives))
col2.metric("Platforms", initiatives["platform"].nunique())
col3.metric("High Privacy Items", (initiatives["privacy_risk"] == "high").sum())

st.subheader("Initiative Table")
st.dataframe(initiatives, use_container_width=True)

st.subheader("Process Mapping")
st.dataframe(process_rows, use_container_width=True)

chart = px.bar(
    initiatives.groupby(["platform", "privacy_risk"]).size().reset_index(name="count"),
    x="platform",
    y="count",
    color="privacy_risk",
    barmode="group",
    title="Initiatives by Platform and Privacy Risk",
)
st.plotly_chart(chart, use_container_width=True)

st.subheader("Solution Register")
st.dataframe(solution_register, use_container_width=True)
