import time
import streamlit as st
from core.portfolio_style import (
    apply_portfolio_style,
    render_page_header
)

import pandas as pd

from core.navigation import render_sidebar

from core.scoring import (
    rank_jobs,
    extract_skills
)

from core.analytics import (
    calculate_overview,
    analyze_skills,
    calculate_score_distribution
)

from core.demo import (
    DEMO_PROFILES,
    get_demo_profile,
    get_demo_jobs
)


# ---------------------------------
# Page configuration
# ---------------------------------

st.set_page_config(
    page_title="Interactive Demo | AI Job Radar",
    page_icon="🚀",
    layout="wide"
)

render_sidebar()

apply_portfolio_style()


# ---------------------------------
# Professional page header
# ---------------------------------

st.html("""
<div style="
    background:linear-gradient(
        135deg,#081B33,#164B80
    );
    padding:36px;
    border-radius:18px;
    color:white;
    margin-bottom:24px;
">
    <div style="
        color:#93C5FD;
        font-size:12px;
        letter-spacing:2px;
        font-weight:700;
    ">
        LIVE MACHINE LEARNING DEMONSTRATION
    </div>

    <h1 style="color:white;">
        Interactive AI Matching Demo
    </h1>

    <p style="color:#CBD5E1;">
        Explore how semantic embeddings,
        skill extraction and keyword similarity
        work together to rank career opportunities.
    </p>
</div>
""")


st.info(
    "All sample career histories and job listings "
    "in this demonstration are fictional. "
    "Match scores are calculated using the "
    "actual AI Job Radar ranking algorithm."
)


# ---------------------------------
# Select sample candidate
# ---------------------------------

st.subheader("1. Choose a Sample Candidate")

profile_name = st.radio(
    "Professional background",
    list(DEMO_PROFILES.keys()),
    horizontal=True
)

profile = get_demo_profile(
    profile_name
)

resume_text = profile["resume"]

resume_skills = sorted(
    extract_skills(resume_text)
)

with st.container(border=True):

    left, right = st.columns([2, 1])

    with left:

        st.markdown(
            f"### {profile['name']}"
        )

        st.write(profile_name)

        st.caption(
            "Illustrative professional profile"
        )

    with right:

        st.metric(
            "Experience",
            profile["experience"]
        )

    st.write(
        "**Education:** "
        + profile["education"]
    )

    st.markdown("**Detected Skills**")

    st.write(", ".join(resume_skills))

    with st.expander("View Sample Resume"):

        st.text(resume_text)


# ---------------------------------
# Show sample dataset
# ---------------------------------

st.subheader("2. Explore the Job Dataset")

jobs = get_demo_jobs()

st.caption(
    f"{len(jobs)} fictional opportunities across "
    "data science, software engineering, "
    "healthcare AI and scientific research."
)

with st.expander("View Sample Job Listings"):

    st.dataframe(

        pd.DataFrame([

            {
                "Job Title": job["title"],
                "Company": job["company_name"]
            }

            for job in jobs

        ]),

        hide_index=True,

        use_container_width=True

    )


# ---------------------------------
# Isolated demo session storage
# ---------------------------------

if "radar_demo_results" not in st.session_state:

    st.session_state.radar_demo_results = {}

demo_results = (
    st.session_state.radar_demo_results
)


# ---------------------------------
# Run actual ranking model
# ---------------------------------

st.subheader("3. Run the AI Matching Engine")

st.caption(
    "The demonstration uses the same ranking "
    "engine as the live application. "
    "No SerpAPI or OpenAI requests are made."
)

if st.button(
    "Run AI Matching Demo",
    type="primary",
    use_container_width=True
):

    try:

        with st.spinner(
            "Computing semantic and skill matches..."
        ):

            start = time.perf_counter()

            ranked = rank_jobs(
                resume_text,
                get_demo_jobs()
            )

            elapsed = (
                time.perf_counter() - start
            )

        demo_results[profile_name] = {

            "jobs": ranked,

            "elapsed": elapsed

        }

    except Exception:

        st.error(
            "Demo ranking could not be completed. "
            "Please check the application logs."
        )


if profile_name not in demo_results:

    st.caption(
        "Click Run AI Matching Demo to "
        "calculate relevance scores."
    )

    st.stop()


# ---------------------------------
# Retrieve calculated results
# ---------------------------------

result = demo_results[profile_name]

ranked_jobs = result["jobs"]

elapsed = result["elapsed"]

if not ranked_jobs:

    st.warning("No demo results were generated.")

    st.stop()


overview = calculate_overview(
    ranked_jobs,
    threshold=70
)

methods = sorted({

    job.get("scoring_method", "Unknown")

    for job in ranked_jobs

})

if any(
    method != "Hybrid AI"
    for method in methods
):

    st.warning(
        "The semantic model was not available "
        "for all results. The engine used "
        "available fallback scoring methods."
    )

else:

    st.success(
        "Hybrid AI ranking completed successfully."
    )


# ---------------------------------
# Overview metrics
# ---------------------------------

st.divider()

st.subheader("4. Matching Results")

a, b, c, d = st.columns(4)

a.metric(
    "Jobs Analyzed",
    len(ranked_jobs)
)

b.metric(
    "Best AI Match",
    f"{overview['highest_score']:.1f}%"
)

c.metric(
    "Average AI Match",
    f"{overview['average_score']:.1f}%"
)

d.metric(
    "Ranking Time",
    f"{elapsed:.2f}s"
)

st.caption(
    "Measured ranking time may include "
    "initial model loading and is not "
    "a standardized performance benchmark."
)

st.caption(
    "Scoring method: " + ", ".join(methods)
)


# ---------------------------------
# Results tabs
# ---------------------------------

ranking_tab, analytics_tab, model_tab = st.tabs([

    "Ranked Opportunities",

    "Skill Analytics",

    "How the Model Works"

])


# ==========================================
# Ranked job cards
# ==========================================

with ranking_tab:

    top_n = st.selectbox(
        "Number of results to display",
        [3, 5, 10, 12],
        index=1
    )

    for index, job in enumerate(
        ranked_jobs[:top_n],
        start=1
    ):

        with st.container(border=True):

            left, right = st.columns([4, 1])

            with left:

                st.markdown(
                    f"### {index}. {job['title']}"
                )

                st.caption(
                    job["company_name"]
                    + " · Fictional listing"
                )

            score = float(
                job.get("match_score", 0)
            )

            with right:

                st.metric(
                    "AI Match",
                    f"{score:.1f}%"
                )

            st.progress(
                min(1.0, max(0.0, score / 100))
            )

            a, b, c = st.columns(3)

            components = [

                (
                    a,
                    "Semantic",
                    job.get("semantic_score")
                ),

                (
                    b,
                    "Skill Coverage",
                    job.get("skill_score")
                ),

                (
                    c,
                    "TF-IDF",
                    job.get("tfidf_score")
                )

            ]

            for column, label, value in components:

                column.metric(

                    label,

                    (
                        f"{value:.1f}%"
                        if value is not None
                        else "N/A"
                    )

                )

            matched = job.get(
                "matched_skills", []
            )

            missing = job.get(
                "missing_skills", []
            )

            if matched:

                st.success(
                    "Matching skills: "
                    + ", ".join(matched)
                )

            if missing:

                st.warning(
                    "Potential skill gaps: "
                    + ", ".join(missing)
                )

            with st.expander(
                "View Sample Job Description"
            ):

                st.text(job["description"])

    st.caption(
        "Scores represent algorithmic relevance "
        "and are not hiring probabilities."
    )


# ==========================================
# Demo analytics
# ==========================================

with analytics_tab:

    st.subheader("Match Score Distribution")

    distribution = pd.DataFrame(

        calculate_score_distribution(
            ranked_jobs
        )

    )

    st.bar_chart(
        distribution,
        x="Score Range",
        y="Jobs",
        color="#2563EB"
    )

    st.subheader("Skill Intelligence")

    skill_rows = analyze_skills(
        ranked_jobs
    )

    demand_col, gap_col = st.columns(2)

    with demand_col:

        st.markdown(
            "#### Most Frequently Mentioned Skills"
        )

        for row in skill_rows[:8]:

            demand = row["Demand (%)"]

            st.write(
                f"{row['Skill']} — {demand:.1f}%"
            )

            st.progress(demand / 100)

    with gap_col:

        st.markdown("#### Potential Skill Gaps")

        gaps = sorted(

            [
                row for row in skill_rows
                if row["Gap Jobs"] > 0
            ],

            key=lambda row: row["Gap Jobs"],

            reverse=True

        )

        for row in gaps[:8]:

            frequency = row["Gap Frequency (%)"]

            st.write(
                f"{row['Skill']} — {frequency:.1f}%"
            )

            st.progress(frequency / 100)

    if skill_rows:

        st.dataframe(

            pd.DataFrame(skill_rows),

            hide_index=True,

            use_container_width=True

        )

    st.caption(
        "These statistics describe only the "
        "fictional demonstration dataset, "
        "not the actual labor market."
    )


# ==========================================
# Explain the technical implementation
# ==========================================

with model_tab:

    st.subheader("Hybrid NLP Ranking Architecture")

    a, b, c = st.columns(3)

    a.metric("Semantic Similarity", "50%")

    b.metric("Skill Coverage", "30%")

    c.metric("TF-IDF Similarity", "20%")

    st.latex(
        r"S = 0.5S_{semantic}"
        r"+0.3S_{skills}"
        r"+0.2S_{TFIDF}"
    )

    st.caption(
        "Default heuristic weights. Available "
        "components are reweighted when "
        "a scoring component is unavailable."
    )

    st.markdown("""

    ### Semantic Matching

    Uses the pretrained all-MiniLM-L6-v2
    Sentence Transformer model to generate
    384-dimensional text embeddings.

    Long documents are divided into overlapping
    chunks. Each job chunk is compared with
    resume chunks using cosine similarity.

    ### Skill Matching

    Uses dictionary-based NLP extraction
    to identify overlapping skills and
    potential gaps.

    ### Keyword Matching

    Uses TF-IDF representations with
    unigram and bigram features followed
    by cosine similarity.

    ### Explainable Ranking

    Combines the available scores into a
    weighted relevance score and ranks
    opportunities in descending order.

    ### Evaluation Status

    The current demonstration illustrates
    model functionality. Formal ranking
    benchmarks and weight optimization
    remain under development.

    """)

    st.link_button(

        "Explore the Source Code",

        "https://github.com/Huta2018/Ai-Job-Radar"

    )


# ---------------------------------
# Final call to action
# ---------------------------------

st.divider()

st.subheader("Ready to Explore Real Opportunities?")

if st.button(
    "Start a Real Job Search",
    type="primary"
):

    st.switch_page("pages/1_Search.py")

st.caption(
    "AI Job Radar · Applied Machine Learning "
    "and Career Intelligence"
)
