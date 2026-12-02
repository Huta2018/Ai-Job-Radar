import streamlit as st

from core.navigation import render_sidebar
from core.search import render_search_form


st.set_page_config(
    page_title="Job Search | AI Job Radar",
    page_icon="🔍",
    layout="wide"
)

render_sidebar()

st.title("🔍 Advanced Job Search")

st.caption(
    "Find opportunities aligned with your "
    "resume and career preferences."
)

render_search_form("dedicated_job_search")
