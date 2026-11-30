import streamlit as st
from core.search import render_search_form
from core.navigation import render_sidebar
# --------------------------------------------------
# Page configuration
# --------------------------------------------------
st.set_page_config(
    page_title="AI Job Radar",
    page_icon="🧭",
    layout="wide"
)

render_sidebar()

# --------------------------------------------------
# Homepage styling
# --------------------------------------------------
st.markdown("""
<style>
.radar-hero {
    background: #102b50;
    color: white;
    padding: 2rem;
    border-radius: 16px;
    margin-bottom: 1.5rem;
}

.radar-hero h1 {
    color: white;
    margin: 0;
    font-size: 2.4rem;
}

.radar-hero p {
    color: #e0eaf8;
    margin-bottom: 0;
}
</style>

<div class="radar-hero">
    <h1>🧭 AI Job Radar</h1>
    <p>
        Find your next opportunity. Discover jobs aligned
        with your skills, experience and career goals.
    </p>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Supported countries
# --------------------------------------------------
countries = [
    ("United States", "us"),
    ("Canada", "ca"),
    ("United Kingdom", "uk"),
    ("Australia", "au"),
    ("Germany", "de"),
    ("Netherlands", "nl"),
    ("India", "in"),
    ("Singapore", "sg")
]

# --------------------------------------------------
# Homepage layout
# --------------------------------------------------
main, info = st.columns([3, 2], gap="large")

# --------------------------------------------------
# Job search section
# --------------------------------------------------
with main:

    st.subheader("Find matching jobs")

    render_search_form("homepage_search")


# --------------------------------------------------
# Information section
# --------------------------------------------------

with info:

    st.subheader("How it works")

    st.markdown("""
    **1. Upload your resume**

   Upload your current resume in PDF or DOCX format.
    """)

    st.markdown("""
    **2. Discover relevant jobs**

    Search job listings and rank them by AI-based
    similarity to your resume.
    """)

    st.markdown("""
    **3. Prepare your application**

    Generate resume improvement suggestions and
    a short cover letter for a selected job.
    """)

    st.info(
        "Your resume is held in session memory by this "
        "application. If you request AI-generated "
        "application materials, extracted resume text "
        "and the job description are sent to OpenAI "
        "for processing."
    )

# --------------------------------------------------
# Footer
# --------------------------------------------------
st.divider()

st.caption(
    "AI Job Radar · Beta | Match scores indicate "
    "text relevance, not hiring probability."
)
