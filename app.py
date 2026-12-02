import streamlit as st
from core.portfolio_style import (
    apply_portfolio_style,
    render_page_header
)


from core.navigation import render_sidebar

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

apply_portfolio_style()


# ---------------------------------
# Professional landing page
# ---------------------------------

render_hero()

# ---------------------------------
# Primary homepage actions
# ---------------------------------

left, right = st.columns(2)

with left:

    if st.button(
        "🔍 Find My Job Matches",
        key="home_search",
        type="primary",
        use_container_width=True
    ):

        st.switch_page("pages/1_Search.py")

with right:

    if st.button(
        "🚀 Interactive Demo",
        key="home_demo",
        use_container_width=True
    ):

        st.switch_page("pages/7_Demo.py")

st.caption(
    "Explore the AI matching engine without "
    "creating an account or uploading a resume."
)

st.markdown(
    "[View Source Code on GitHub]"
    "(https://github.com/Huta2018/Ai-Job-Radar)"
)

# ---------------------------------
# Technical capabilities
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
# How AI Job Radar works
# ---------------------------------

st.divider()

st.html("""
<div class="radar-section">
    <h2>How AI Job Radar Works</h2>
    <p>From resume upload to your next opportunity.</p>
</div>
""")

steps = st.columns(4)

workflow = [

    (
        "📄",
        "01 — Upload",
        "Provide your PDF or DOCX resume."
    ),

    (
        "🔍",
        "02 — Discover",
        "Find jobs based on your career preferences."
    ),

    (
        "🧠",
        "03 — Analyze",
        "Explore semantic matches and skill gaps."
    ),

    (
        "🎯",
        "04 — Apply",
        "Prepare documents and track applications."
    )

]

for column, (icon, heading, description) in zip(
    steps, workflow
):

    with column:

        with st.container(border=True):

            st.markdown(f"## {icon}")

            st.markdown(f"**{heading}**")

            st.caption(description)


with st.expander("Privacy and Data Processing"):

    st.write(
        "Uploaded resumes are processed within "
        "the current application session."
    )

    st.write(
        "AI document generation sends extracted "
        "resume text and job descriptions to OpenAI."
    )

    st.write(
        "Permanent authenticated workspace "
        "storage is under development."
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
