import streamlit as st

from core.navigation import render_sidebar
from core.search import render_search_form

from core.branding import (
    apply_branding,
    render_hero,
    render_capabilities,
    render_features,
    render_technology,
    render_footer
)


# ---------------------------------
# Page configuration
# ---------------------------------

st.set_page_config(

    page_title="AI Job Radar | Career Intelligence",

    page_icon="🧭",

    layout="wide"

)


apply_branding()

render_sidebar()


# ---------------------------------
# Professional landing page
# ---------------------------------

render_hero()

left, right = st.columns(2)

with left:

    if st.button(

        "🔍 Find My Job Matches",

        type="primary",

        use_container_width=True

    ):

        st.switch_page("pages/1_Search.py")

with right:

    st.link_button(

        "View Project on GitHub",

        "https://github.com/Huta2018/Ai-Job-Radar",

        use_container_width=True

    )


# ---------------------------------
# Technical capability metrics
# ---------------------------------

render_capabilities()


# ---------------------------------
# Application features
# ---------------------------------

render_features()


# ---------------------------------
# Explore career workspace
# ---------------------------------

st.subheader("Explore Your Career Workspace")

col1, col2, col3 = st.columns(3)

with col1:

    with st.container(border=True):

        st.markdown("### 📄 Resume Studio")

        st.caption(
            "Create tailored resumes and "
            "professional cover letters."
        )

        st.page_link(

            "pages/5_Resume_Studio.py",

            label="Open Resume Studio",

            icon="📄"

        )

with col2:

    with st.container(border=True):

        st.markdown("### 📊 Career Analytics")

        st.caption(
            "Understand your skills and "
            "resume-job relevance."
        )

        st.page_link(

            "pages/6_Career_Analytics.py",

            label="Explore Analytics",

            icon="📊"

        )

with col3:

    with st.container(border=True):

        st.markdown("### 📋 Application Tracker")

        st.caption(
            "Manage your opportunities "
            "and application progress."
        )

        st.page_link(

            "pages/3_Applied.py",

            label="Track Applications",

            icon="📋"

        )


# ---------------------------------
# Inline advanced search
# ---------------------------------

st.divider()

st.subheader("Discover Your Next Opportunity")

st.caption(
    "Upload your resume and personalize "
    "your job search."
)

search_col, info_col = st.columns(
    [3, 2],
    gap="large"
)

with search_col:

    render_search_form("homepage_search_v3")

with info_col:

    st.markdown("### How it works")

    st.markdown("""

    **01 — Upload your resume**

    Provide your current PDF or DOCX resume.

    **02 — Discover opportunities**

    Retrieve job listings based on your
    career preferences.

    **03 — Analyze your AI matches**

    Compare semantic relevance, skill
    coverage and keyword similarity.

    **04 — Prepare your application**

    Save opportunities and generate
    personalized application documents.

    """)

    with st.expander("Privacy and data processing"):

        st.write(
            "Your uploaded resume is processed "
            "within the current application session."
        )

        st.write(
            "If you request AI-generated documents, "
            "the extracted resume text and job "
            "description are sent to OpenAI."
        )

        st.write(
            "Permanent authenticated workspace "
            "storage is still under development."
        )


# ---------------------------------
# Technology stack
# ---------------------------------

render_technology()


# ---------------------------------
# Portfolio information
# ---------------------------------

with st.expander("About This Project"):

    st.markdown("""

    ### AI Job Radar

    AI Job Radar is an independent applied AI
    and machine learning project designed to
    address the challenge of finding relevant
    career opportunities.

    The platform combines:

    - Live job data ingestion
    - Natural language processing
    - Transformer-based semantic embeddings
    - Explainable relevance ranking
    - Rule-based skill extraction
    - Generative AI workflows
    - Interactive career analytics
    - Session-level performance optimization

    The matching model uses a weighted combination
    of semantic similarity, skill coverage and
    TF-IDF cosine similarity.

    The initial scoring weights are heuristic.
    Formal ranking evaluation and benchmarking
    are planned.

    """)

    st.link_button(

        "Explore Source Code",

        "https://github.com/Huta2018/Ai-Job-Radar"

    )


render_footer()
