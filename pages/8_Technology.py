import streamlit as st
from core.portfolio_style import (
    apply_portfolio_style,
    render_page_header
)

import pandas as pd

from core.navigation import render_sidebar

from core.scoring import (
    MODEL_NAME,
    SEMANTIC_WEIGHT,
    SKILL_WEIGHT,
    TFIDF_WEIGHT
)


# ---------------------------------
# Page configuration
# ---------------------------------

st.set_page_config(
    page_title="Technology | AI Job Radar",
    page_icon="⚙️",
    layout="wide"
)

render_sidebar()

apply_portfolio_style()


# ---------------------------------
# Professional page header
# ---------------------------------

st.html("""
<div style="
    background: linear-gradient(
        135deg, #081B33, #164B80
    );
    padding: 38px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
">

    <div style="
        color: #93C5FD;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 2px;
    ">
        ENGINEERING · MACHINE LEARNING · NLP
    </div>

    <h1 style="color: white;">
        Technology & Architecture
    </h1>

    <p style="color: #CBD5E1;">
        A transparent look at the intelligence
        powering AI Job Radar.
    </p>

    <p style="color: #93C5FD;">
        Developed by Huta Raj Banjade, Ph.D.
    </p>

</div>
""")


# ---------------------------------
# Technical specifications
# ---------------------------------

a, b, c, d = st.columns(4)

a.metric("Embedding Dimensions", "384")

b.metric("Ranking Components", "3")

c.metric("Max Jobs per Search", "100")

d.metric("Ranking API Cost", "$0")

st.caption(
    "Ranking runs locally on the application server. "
    "Live job retrieval, generative AI and hosting "
    "may incur separate costs."
)


# ---------------------------------
# Technical navigation
# ---------------------------------

(
    architecture_tab,
    algorithm_tab,
    simulator_tab,
    engineering_tab,
    evaluation_tab
) = st.tabs([

    "System Architecture",

    "AI Methodology",

    "Score Simulator",

    "Engineering",

    "Model Evaluation"

])


# ==========================================
# TAB 1 — System Architecture
# ==========================================

with architecture_tab:

    st.subheader("End-to-End System Architecture")

    st.graphviz_chart("""
    digraph G {

        graph [
            rankdir=TB,
            bgcolor="transparent",
            pad=0.3,
            nodesep=0.4,
            ranksep=0.55
        ]

        node [
            shape=box,
            style="rounded,filled",
            fillcolor="#E8F0FC",
            color="#A9BED9",
            fontcolor="#102B50",
            fontname="Arial",
            fontsize=11,
            margin="0.2,0.15"
        ]

        edge [
            color="#6485AB",
            arrowsize=0.7
        ]

        Resume [
            label="Resume Upload\\nPDF / DOCX"
        ]

        Jobs [
            label="Job Retrieval\\nSerpAPI"
        ]

        Sample [
            label="Fictional Demo Data"
        ]

        Processing [
            label="Text Extraction & Normalization"
        ]

        Filtering [
            label="Search Preferences & Deduplication"
        ]

        Semantic [
            label="MiniLM\\nSemantic Embeddings"
        ]

        Skills [
            label="Rule-Based NLP\\nSkill Extraction"
        ]

        TFIDF [
            label="TF-IDF\\nKeyword Similarity"
        ]

        Ranking [
            label="Hybrid Ranking Engine",
            fillcolor="#102B50",
            fontcolor="white"
        ]

        Results [
            label="Explainable Job Matches"
        ]

        Analytics [
            label="Career Analytics"
        ]

        Tracker [
            label="Application Tracker"
        ]

        Studio [
            label="Resume Studio"
        ]

        OpenAI [
            label="OpenAI API\\nDocument Generation"
        ]

        Session [
            label="Private Session State"
        ]

        Database [
            label="Supabase\\nDatabase Foundation",
            style="rounded,dashed,filled"
        ]

        Resume -> Processing

        Jobs -> Filtering

        Sample -> Processing

        Sample -> Filtering

        Processing -> Semantic
        Processing -> Skills
        Processing -> TFIDF

        Filtering -> Semantic
        Filtering -> Skills
        Filtering -> TFIDF

        Semantic -> Ranking
        Skills -> Ranking
        TFIDF -> Ranking

        Ranking -> Results

        Results -> Analytics
        Results -> Tracker
        Results -> Studio

        Studio -> OpenAI

        Tracker -> Session
        Studio -> Session

        Session -> Database [
            style=dashed,
            label="planned persistence"
        ]

        { rank=same; Resume; Jobs; Sample }

        { rank=same; Semantic; Skills; TFIDF }

        { rank=same; Analytics; Tracker; Studio }
    }
    """)

    st.caption(
        "Dashed connections indicate planned "
        "integration rather than completed "
        "persistent workspace storage."
    )

    st.divider()

    st.subheader("Data Processing Pipeline")

    stages = [

        (
            "01 — Data Ingestion",
            "Extract resume text from PDF and DOCX "
            "files and retrieve job descriptions."
        ),

        (
            "02 — Preprocessing",
            "Normalize text, remove duplicate job "
            "listings and apply search preferences."
        ),

        (
            "03 — Feature Extraction",
            "Generate semantic embeddings, "
            "dictionary-based skills and TF-IDF vectors."
        ),

        (
            "04 — Relevance Ranking",
            "Combine available similarity components "
            "into a weighted relevance score."
        ),

        (
            "05 — Career Intelligence",
            "Present ranked jobs, explainable scores, "
            "skill gaps and career analytics."
        )

    ]

    for heading, description in stages:

        with st.container(border=True):

            st.markdown(f"**{heading}**")

            st.write(description)


# ==========================================
# TAB 2 — AI Methodology
# ==========================================

with algorithm_tab:

    st.subheader("Hybrid Natural Language Processing")

    st.write(
        "The matching engine combines semantic, "
        "skill-based and lexical relevance."
    )

    a, b, c = st.columns(3)

    a.metric(
        "Semantic Weight",
        f"{SEMANTIC_WEIGHT * 100:.0f}%"
    )

    b.metric(
        "Skill Weight",
        f"{SKILL_WEIGHT * 100:.0f}%"
    )

    c.metric(
        "TF-IDF Weight",
        f"{TFIDF_WEIGHT * 100:.0f}%"
    )

    st.latex(
        r"S_{\mathrm{hybrid}}="
        + f"{SEMANTIC_WEIGHT:.2f}"
        + r"S_{\mathrm{semantic}}+"
        + f"{SKILL_WEIGHT:.2f}"
        + r"S_{\mathrm{skills}}+"
        + f"{TFIDF_WEIGHT:.2f}"
        + r"S_{\mathrm{TFIDF}}"
    )

    st.caption(
        "Default weights are heuristic and have "
        "not yet been optimized on labeled data."
    )

    st.divider()

    st.subheader("1. Semantic Embedding Model")

    st.code(MODEL_NAME)

    st.markdown("""
The pretrained Sentence Transformer converts text
into 384-dimensional embeddings.

The system compares the contextual meaning of
resume and job-description chunks rather than
relying exclusively on identical keywords.
    """)

    st.latex(
        r"\cos(\theta)="
        r"\frac{\mathbf{r}\cdot\mathbf{j}}"
        r"{\|\mathbf{r}\|\|\mathbf{j}\|}"
    )

    st.markdown("""
### Long-document processing

- Split documents into approximately
  100-word chunks.
- Maintain a 20-word overlap.
- Generate normalized embeddings.
- Compare all job chunks with resume chunks.
- Average the best match for each job chunk.
    """)

    st.latex(
        r"S_{\mathrm{semantic}}="
        r"100\cdot\operatorname{clip}"
        r"\left("
        r"\frac{1}{M}"
        r"\sum_{i=1}^{M}"
        r"\max_{j}\cos(\mathbf{J}_i,\mathbf{R}_j),"
        r"0,1\right)"
    )

    st.caption(
        "Word-based chunking reduces truncation "
        "but does not guarantee that every chunk "
        "fits the model's token limit."
    )

    st.divider()

    st.subheader("2. Skill Coverage")

    st.write(
        "Regular expressions and a skill alias "
        "dictionary detect skills in resumes "
        "and job descriptions."
    )

    st.latex(
        r"S_{\mathrm{skills}}="
        r"100\frac{|R_s\cap J_s|}{|J_s|}"
    )

    st.code(
        'matched = resume_skills & job_skills\n'
        'missing = job_skills - resume_skills',
        language="python"
    )

    st.caption(
        "Skill mentions are not independently "
        "verified qualifications. Required and "
        "preferred skills are not yet distinguished."
    )

    st.divider()

    st.subheader("3. TF-IDF Keyword Similarity")

    st.write(
        "The lexical matching component uses "
        "unigrams, bigrams, English stop-word "
        "removal and sublinear term frequency."
    )

    st.latex(
        r"\mathrm{IDF}(t)="
        r"\log\left(\frac{1+N}{1+DF(t)}\right)+1"
    )

    st.latex(
        r"\mathrm{TF}(t)=1+\log(f_t)"
        r"\quad(f_t>0)"
    )

    st.code("""
TfidfVectorizer(
    stop_words="english",
    ngram_range=(1, 2),
    sublinear_tf=True
)
""", language="python")

    st.caption(
        "TF-IDF is fitted on the resume and "
        "current job collection. Its values "
        "can change between search samples."
    )

    st.divider()

    st.subheader("4. Missing-Component Handling")

    st.latex(
        r"S_{\mathrm{final}}="
        r"\frac{\sum_{k\in A}w_kS_k}"
        r"{\sum_{k\in A}w_k}"
    )

    st.write(
        "A represents the available scoring "
        "components. If semantic inference fails "
        "or no dictionary skills are detected, "
        "the remaining weights are normalized."
    )

    st.warning(
        "Match scores represent algorithmic "
        "relevance, not the probability of "
        "receiving an interview or job offer."
    )


# ==========================================
# TAB 3 — Interactive Score Simulator
# ==========================================

with simulator_tab:

    st.subheader("Explore the Hybrid Scoring Engine")

    st.caption(
        "Adjust the component scores to understand "
        "how the weighted ranking formula behaves."
    )

    left, right = st.columns([3, 2])

    with left:

        semantic_enabled = st.checkbox(
            "Semantic model available",
            value=True
        )

        semantic = st.slider(
            "Semantic similarity",
            0.0, 100.0, 80.0,
            disabled=not semantic_enabled
        )

        skill_enabled = st.checkbox(
            "Detected job skills available",
            value=True
        )

        skills = st.slider(
            "Skill coverage",
            0.0, 100.0, 90.0,
            disabled=not skill_enabled
        )

        tfidf = st.slider(
            "TF-IDF similarity",
            0.0, 100.0, 45.0
        )

    components = [

        (
            "Semantic",
            semantic,
            SEMANTIC_WEIGHT
            if semantic_enabled else 0.0
        ),

        (
            "Skills",
            skills,
            SKILL_WEIGHT
            if skill_enabled else 0.0
        ),

        (
            "TF-IDF",
            tfidf,
            TFIDF_WEIGHT
        )

    ]

    total_weight = sum(
        weight
        for _, _, weight in components
    )

    score = sum(
        value * weight
        for _, value, weight in components
    ) / total_weight

    contributions = [

        {
            "Component": name,

            "Input Score": value,

            "Effective Weight (%)": round(
                weight / total_weight * 100, 2
            ),

            "Contribution": round(
                value * weight / total_weight, 2
            )
        }

        for name, value, weight in components

    ]

    with right:

        with st.container(border=True):

            st.metric(
                "Final AI Match Score",
                f"{score:.2f}%"
            )

            st.progress(score / 100)

            st.caption(
                "Calculated from the active "
                "scoring components."
            )

            if not semantic_enabled:

                st.info(
                    "Semantic fallback is active."
                )

    st.divider()

    st.subheader("Component Contributions")

    frame = pd.DataFrame(contributions)

    st.bar_chart(
        frame,
        x="Component",
        y="Contribution",
        color="#2563EB"
    )

    st.dataframe(
        frame,
        hide_index=True,
        use_container_width=True
    )

    st.caption(
        "This simulator demonstrates the mathematical "
        "formula. It does not perform new embedding "
        "inference or evaluate real candidates."
    )

    st.page_link(
        "pages/7_Demo.py",
        label="Run the Actual Machine Learning Demo",
        icon="🚀"
    )


# ==========================================
# TAB 4 — Engineering
# ==========================================

with engineering_tab:

    st.subheader("Engineering Design Decisions")

    decisions = [

        (
            "API Efficiency",
            "Cached job retrieval, pagination limits, "
            "duplicate removal and request timeouts."
        ),

        (
            "Model Resource Management",
            "Reuse the Sentence Transformer model "
            "instead of loading it on every interaction."
        ),

        (
            "Session-Level Scoring Cache",
            "Reuse ranked job results when the resume "
            "and retrieved job sample remain unchanged."
        ),

        (
            "Modular Architecture",
            "Separate ingestion, ranking, analytics, "
            "document generation and interface modules."
        ),

        (
            "Graceful Degradation",
            "Continue with available ranking components "
            "when semantic inference is unavailable."
        ),

        (
            "Data Privacy",
            "Keep uploaded resumes and workspace "
            "records in session state. Disclose "
            "external AI document processing."
        ),

        (
            "Database Security Foundation",
            "Supabase tables and row-level security "
            "policies have been configured. "
            "Authentication and persistent storage "
            "integration require further testing."
        )

    ]

    for heading, description in decisions:

        with st.container(border=True):

            st.markdown(f"**{heading}**")

            st.write(description)

    st.divider()

    st.subheader("Technology Stack")

    technologies = [

        ("Python", "Application and ML backend"),

        ("Streamlit", "Interactive user interface"),

        ("Sentence Transformers", "Semantic embeddings"),

        ("PyTorch", "Transformer inference"),

        ("Scikit-learn", "TF-IDF and cosine similarity"),

        ("NumPy", "Vector and matrix operations"),

        ("Pandas", "Career analytics"),

        ("SerpAPI", "Live job retrieval"),

        ("OpenAI", "Generative application documents"),

        ("Supabase", "Authentication and database"),

        ("GitHub", "Version control and development"),

        ("Streamlit Cloud", "Deployment infrastructure")

    ]

    st.dataframe(

        pd.DataFrame(
            technologies,
            columns=["Technology", "Purpose"]
        ),

        hide_index=True,

        use_container_width=True

    )


# ==========================================
# TAB 5 — Model Evaluation
# ==========================================

with evaluation_tab:

    st.subheader("Machine Learning Evaluation")

    st.info(
        "Formal ranking benchmarks are planned. "
        "No unverified accuracy or performance "
        "improvement is reported."
    )

    st.markdown("""
### Experimental design

The evaluation will compare individual ranking
components with the combined hybrid model using
human-labeled resume-job relevance data.
    """)

    models = [

        ["TF-IDF Baseline", False, False, True],

        ["Semantic Baseline", True, False, False],

        ["Skill Baseline", False, True, False],

        ["Hybrid Model", True, True, True]

    ]

    st.dataframe(

        pd.DataFrame(
            models,
            columns=[
                "Model",
                "Semantic",
                "Skills",
                "TF-IDF"
            ]
        ),

        hide_index=True,

        use_container_width=True

    )

    st.subheader("Planned Evaluation Metrics")

    with st.expander("Precision@K"):

        st.latex(
            r"P@K=\frac{"
            r"\text{Relevant results in top }K"
            r"}{K}"
        )

        st.write(
            "Measures the proportion of top-ranked "
            "opportunities that are relevant."
        )

    with st.expander("Recall@K"):

        st.latex(
            r"R@K=\frac{"
            r"\text{Relevant results in top }K"
            r"}{\text{Total relevant results}}"
        )

        st.write(
            "Measures retrieval coverage "
            "within a labeled candidate set."
        )

    with st.expander("Normalized Discounted Cumulative Gain"):

        st.latex(
            r"NDCG@K=\frac{DCG@K}{IDCG@K}"
        )

        st.latex(
            r"DCG@K=\sum_{i=1}^{K}"
            r"\frac{2^{rel_i}-1}"
            r"{\log_2(i+1)}"
        )

        st.write(
            "Measures ranking quality using "
            "graded relevance labels."
        )

    with st.expander("Mean Reciprocal Rank"):

        st.latex(
            r"MRR=\frac{1}{Q}"
            r"\sum_{q=1}^{Q}"
            r"\frac{1}{rank_q}"
        )

        st.write(
            "Measures how early the first "
            "relevant result appears."
        )

    with st.expander("Inference Latency"):

        st.write(
            "Measure cold-start model loading and "
            "warm inference latency separately."
        )

    st.divider()

    st.subheader("Research Roadmap")

    st.markdown("""
- Build a labeled resume-job evaluation dataset.
- Define consistent relevance annotation criteria.
- Compare baseline ranking methods.
- Conduct component ablation experiments.
- Optimize weights using validation data.
- Evaluate final performance on held-out data.
- Report ranking metrics and latency.
    """)


# ---------------------------------
# Footer
# ---------------------------------

st.divider()

left, right = st.columns(2)

with left:

    st.link_button(
        "Explore GitHub Source Code",
        "https://github.com/Huta2018/Ai-Job-Radar",
        use_container_width=True
    )

with right:

    st.page_link(
        "pages/7_Demo.py",
        label="Explore Interactive Demo",
        icon="🚀"
    )

st.caption(
    "AI Job Radar · Designed and Developed by "
    "Huta Raj Banjade, Ph.D."
)
