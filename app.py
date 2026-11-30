
import streamlit as st

# --------------------------------------------------
# Page configuration
# --------------------------------------------------
st.set_page_config(
    page_title="AI Job Radar",
    page_icon="🧭",
    layout="wide"
)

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
    st.caption("Start with your resume and target role.")

    with st.form("home_search"):

        resume_file = st.file_uploader(
            "Upload your resume (PDF or DOCX)",
            type=["pdf", "docx"]
        )

        role = st.text_input(
            "Target job role",
            placeholder="e.g., Data Scientist",
            value=st.session_state.get("query", "")
        )

        country = st.selectbox(
            "Country",
            countries,
            format_func=lambda x: x[0],
            index=next(
                (
                    i for i, c in enumerate(countries)
                    if c[1] == st.session_state.get("country_code")
                ),
                0
            )
        )

        submitted = st.form_submit_button(
            "Find Matching Jobs",
            type="primary",
            use_container_width=True
        )

    # Validate inputs and navigate to Results
    if submitted:

        if not role.strip():
            st.warning("Please enter a job role.")

        elif resume_file is None or resume_file.size == 0:
            st.warning("Please upload a nonempty PDF or DOCX resume.")

        else:

            st.session_state.update(
                query=role.strip(),
                country_name=country[0],
                country_code=country[1],
                resume_bytes=resume_file.getvalue()
            )

            st.switch_page("pages/2_Results.py")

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

    Search job listings and rank them by text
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
