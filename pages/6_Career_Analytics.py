import streamlit as st
import pandas as pd

from datetime import date

from core.navigation import render_sidebar
from core.tracker import get_applications

from core.analytics import (
    get_score,
    calculate_overview,
    calculate_score_distribution,
    analyze_skills,
    analyze_work_arrangements,
    analyze_employment_types,
    analyze_experience_levels,
    analyze_companies,
    analyze_salary,
    analyze_applications,
    generate_recommendations,
    export_csv
)


# ---------------------------------
# Page configuration
# ---------------------------------

st.set_page_config(
    page_title="Career Analytics | AI Job Radar",
    page_icon="📊",
    layout="wide"
)

render_sidebar()


# ---------------------------------
# Branded header
# ---------------------------------

st.markdown("""
<style>
.analytics-header {
    background: #102b50;
    color: white;
    padding: 1.5rem 2rem;
    border-radius: 16px;
    margin-bottom: 1.5rem;
}

.analytics-header h1 {
    color: white;
    margin: 0;
}

.analytics-header p {
    color: #e0eaf8;
    margin-bottom: 0;
}
</style>

<div class="analytics-header">
    <h1>📊 Career Analytics</h1>
    <p>
        Turn your job search into actionable
        career intelligence.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------------------------
# Load existing session data
# ---------------------------------

jobs = st.session_state.get(
    "ranked_jobs", []
) or []

applications = list(
    get_applications().values()
)

st.caption(
    "Analytics are based on your most recently "
    "ranked job results and current-session "
    "application records."
)

st.info(
    "This dashboard does not make additional "
    "job search or OpenAI API requests."
)


# ---------------------------------
# Dashboard controls
# ---------------------------------

threshold = st.slider(
    "High-match score threshold",
    min_value=0,
    max_value=100,
    value=70,
    step=5,
    help=(
        "Defines which jobs count as high-match "
        "opportunities in this dashboard. "
        "This is a relevance threshold, "
        "not a hiring probability."
    )
)


# ---------------------------------
# Calculate metrics
# ---------------------------------

overview = calculate_overview(
    jobs,
    threshold=threshold
)

skills = analyze_skills(jobs)

companies = analyze_companies(jobs)

salary_jobs = analyze_salary(jobs)


# ---------------------------------
# Dashboard overview
# ---------------------------------

st.subheader("Career Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Jobs Analyzed",
    overview["total_jobs"]
)

col2.metric(
    "Average AI Match",
    f"{overview['average_score']:.1f}%"
    if jobs else "N/A"
)

col3.metric(
    "Best AI Match",
    f"{overview['highest_score']:.1f}%"
    if jobs else "N/A"
)

col4.metric(
    "High-Match Jobs",
    overview["high_match_jobs"]
)

if jobs:

    st.progress(
        overview["high_match_percentage"] / 100
    )

    st.caption(
        f"{overview['high_match_percentage']:.1f}% "
        f"of analyzed jobs scored at least "
        f"{threshold}."
    )

else:

    st.warning(
        "No ranked job results are available yet. "
        "Perform a job search to unlock "
        "your career analytics."
    )

    st.page_link(
        "pages/1_Search.py",
        label="Start Job Search",
        icon="🔍"
    )


# ---------------------------------
# Analytics navigation tabs
# ---------------------------------

st.divider()

(
    match_tab,
    skill_tab,
    market_tab,
    pipeline_tab,
    recommendation_tab
) = st.tabs([

    "🎯 Match Analysis",

    "🧠 Skill Intelligence",

    "📈 Job Market",

    "📋 Application Pipeline",

    "💡 Career Recommendations"

])


# ==========================================
# TAB 1: Match analysis
# ==========================================

with match_tab:

    if not jobs:

        st.info(
            "Complete a job search to view "
            "match score analytics."
        )

    else:

        st.subheader(
            "Resume–Job Match Distribution"
        )

        distribution = pd.DataFrame(
            calculate_score_distribution(jobs)
        )

        st.bar_chart(
            distribution,
            x="Score Range",
            y="Jobs",
            color="#2563EB"
        )

        a, b = st.columns(2)

        a.metric(
            "Median AI Match",
            f"{overview['median_score']:.1f}%"
        )

        b.metric(
            "Below Selected Threshold",
            len(jobs) - overview["high_match_jobs"]
        )

        st.divider()

        st.subheader("Top Matching Opportunities")

        top_jobs = sorted(
            jobs,
            key=get_score,
            reverse=True
        )[:10]

        rows = []

        for job in top_jobs:

            rows.append({

                "Job Title": str(
                    job.get("title") or "Unknown"
                ),

                "Company": str(
                    job.get("company_name")
                    or "Unknown"
                ),

                "Location": str(
                    job.get("location")
                    or "Unknown"
                ),

                "AI Match (%)": get_score(job)
            })

        st.dataframe(
            pd.DataFrame(rows),
            hide_index=True,
            use_container_width=True
        )

        st.divider()

        st.subheader("Average Scoring Components")

        component_rows = []

        for field, label in [

            ("semantic_score", "Semantic"),

            ("skill_score", "Skill Coverage"),

            ("tfidf_score", "TF-IDF")

        ]:

            values = [

                float(job[field])

                for job in jobs

                if job.get(field) is not None

            ]

            component_rows.append({

                "Component": label,

                "Average Score": (
                    round(
                        sum(values) / len(values),
                        1
                    )
                    if values else None
                ),

                "Jobs Scored": len(values)
            })

        st.dataframe(
            pd.DataFrame(component_rows),
            hide_index=True,
            use_container_width=True
        )

        methods = sorted({

            str(job.get("scoring_method") or "Unknown")

            for job in jobs

        })

        st.caption(
            "Scoring methods: " + ", ".join(methods)
        )

        st.caption(
            "Scores describe algorithmic relevance, "
            "not the probability of getting hired."
        )


# ==========================================
# TAB 2: Skill intelligence
# ==========================================

with skill_tab:

    st.subheader("Skill Demand and Resume Coverage")

    if not skills:

        st.info(
            "No dictionary-based skills are "
            "available in the current job sample."
        )

    else:

        top_n = st.selectbox(
            "Number of skills to display",
            [5, 10, 15, 20],
            index=1
        )

        demand_df = pd.DataFrame(
            skills[:top_n]
        )

        gaps = sorted(

            [
                row for row in skills
                if row["Gap Jobs"] > 0
            ],

            key=lambda row: row["Gap Jobs"],

            reverse=True

        )[:top_n]

        left, right = st.columns(2)

        with left:

            st.markdown(
                "#### Most Frequently Mentioned Skills"
            )

            for row in skills[:top_n]:

                st.write(
                    f"**{row['Skill']}** — "
                    f"{row['Demand (%)']:.1f}%"
                )

                st.progress(
                    row["Demand (%)"] / 100
                )

        with right:

            st.markdown(
                "#### Potential Skill Gaps"
            )

            if not gaps:

                st.success(
                    "No unmatched dictionary "
                    "skills were detected."
                )

            for row in gaps:

                st.write(
                    f"**{row['Skill']}** — "
                    f"{row['Gap Frequency (%)']:.1f}%"
                )

                st.progress(
                    row["Gap Frequency (%)"] / 100
                )

        st.divider()

        st.subheader("Detailed Skill Analysis")

        st.dataframe(
            pd.DataFrame(skills),
            hide_index=True,
            use_container_width=True
        )

        st.download_button(

            "Download Skill Analytics (CSV)",

            data=export_csv(skills),

            file_name="skill_analytics.csv",

            mime="text/csv"

        )

        st.caption(
            "Demand percentages represent the "
            "current analyzed job sample. "
            "A skill mention does not necessarily "
            "mean a mandatory requirement."
        )


# ==========================================
# TAB 3: Job market analytics
# ==========================================

with market_tab:

    if not jobs:

        st.info(
            "Complete a job search to view "
            "job market analytics."
        )

    else:

        st.subheader("Work Arrangement")

        work_df = pd.DataFrame(
            analyze_work_arrangements(jobs)
        )

        st.bar_chart(
            work_df,
            x="Work Arrangement",
            y="Jobs",
            color="#2563EB"
        )

        st.divider()

        left, right = st.columns(2)

        with left:

            st.subheader("Employment Types")

            st.bar_chart(
                pd.DataFrame(
                    analyze_employment_types(jobs)
                ),
                x="Employment Type",
                y="Jobs"
            )

        with right:

            st.subheader("Experience Levels")

            st.bar_chart(
                pd.DataFrame(
                    analyze_experience_levels(jobs)
                ),
                x="Experience Level",
                y="Jobs"
            )

        st.divider()

        st.subheader("Top Matching Companies")

        st.dataframe(
            pd.DataFrame(companies),
            hide_index=True,
            use_container_width=True
        )

        st.download_button(

            "Download Company Analytics (CSV)",

            data=export_csv(companies),

            file_name="company_analytics.csv",

            mime="text/csv"

        )

        # ---------------------------------
        # Salary intelligence
        # ---------------------------------

        st.divider()

        st.subheader("Salary Intelligence")

        coverage = (
            len(salary_jobs) / len(jobs) * 100
        )

        a, b = st.columns(2)

        a.metric(
            "Jobs With Salary Information",
            len(salary_jobs)
        )

        b.metric(
            "Salary Disclosure Rate",
            f"{coverage:.1f}%"
        )

        if salary_jobs:

            st.dataframe(
                pd.DataFrame(salary_jobs),
                hide_index=True,
                use_container_width=True
            )

            st.download_button(

                "Download Salary Data (CSV)",

                data=export_csv(salary_jobs),

                file_name="salary_analytics.csv",

                mime="text/csv"

            )

        else:

            st.info(
                "No salary information was "
                "provided for the current jobs."
            )

        st.caption(
            "Salary values are displayed as "
            "reported by the job provider. "
            "Different currencies and hourly "
            "or annual rates are not combined."
        )


# ==========================================
# TAB 4: Application pipeline
# ==========================================

with pipeline_tab:

    st.subheader("Application Pipeline")

    counts = {
        row["Status"]: row["Applications"]

        for row in analyze_applications(
            applications
        )
    }

    a, b, c, d = st.columns(4)

    a.metric(
        "Total Tracked",
        len(applications)
    )

    b.metric(
        "Active Applications",
        counts["Applied"] + counts["Interview"]
    )

    c.metric(
        "Current Interviews",
        counts["Interview"]
    )

    d.metric(
        "Current Offers",
        counts["Offer"]
    )

    if applications:

        pipeline_df = pd.DataFrame(
            analyze_applications(applications)
        )

        st.bar_chart(
            pipeline_df,
            x="Status",
            y="Applications",
            color="#2563EB"
        )

        st.subheader("Application Summary")

        application_rows = []

        for record in applications:

            application_rows.append({

                "Job Title": record.get("title", ""),

                "Company": record.get("company", ""),

                "Status": record.get("status", ""),

                "AI Match (%)": record.get(
                    "match_score", 0
                ),

                "Applied Date": record.get(
                    "applied_at", ""
                ),

                "Interview Date": record.get(
                    "interview_date", ""
                )
            })

        st.dataframe(
            pd.DataFrame(application_rows),
            hide_index=True,
            use_container_width=True
        )

        st.download_button(

            "Download Pipeline Analytics (CSV)",

            data=export_csv(application_rows),

            file_name="application_analytics.csv",

            mime="text/csv"

        )

    else:

        st.info(
            "Save jobs or mark them as applied "
            "to build your application pipeline."
        )

    st.page_link(
        "pages/3_Applied.py",
        label="Manage Applications",
        icon="📋"
    )


# ==========================================
# TAB 5: Career recommendations
# ==========================================

with recommendation_tab:

    st.subheader(
        "Personalized Career Recommendations"
    )

    recommendations = generate_recommendations(
        overview,
        skills,
        threshold
    )

    if recommendations:

        for index, recommendation in enumerate(
            recommendations,
            start=1
        ):

            with st.container(border=True):

                st.markdown(
                    f"**Recommendation {index}**"
                )

                st.write(recommendation)

        recommendation_text = "\n\n".join(

            f"{index}. {recommendation}"

            for index, recommendation in enumerate(
                recommendations,
                start=1
            )

        )

        st.download_button(

            "Download Career Recommendations",

            data=recommendation_text.encode("utf-8"),

            file_name="career_recommendations.txt",

            mime="text/plain"

        )

    else:

        st.info(
            "Run a job search to generate "
            "data-driven career recommendations."
        )

    st.caption(
        "Recommendations are generated from "
        "your match scores and detected skills. "
        "No generative AI request is made."
    )


# ==========================================
# Export complete job analytics
# ==========================================

if jobs:

    st.divider()

    st.subheader("Export Job Analytics")

    export_rows = []

    for job in jobs:

        details = (
            job.get("detected_extensions") or {}
        )

        export_rows.append({

            "Job Title": job.get("title", ""),

            "Company": job.get("company_name", ""),

            "Location": job.get("location", ""),

            "AI Match (%)": get_score(job),

            "Semantic Score": job.get(
                "semantic_score"
            ),

            "Skill Score": job.get("skill_score"),

            "Keyword Score": job.get("tfidf_score"),

            "Scoring Method": job.get(
                "scoring_method", ""
            ),

            "Work Arrangement": job.get(
                "work_arrangement", "Unknown"
            ),

            "Experience Level": job.get(
                "experience_level", "Unknown"
            ),

            "Salary": details.get("salary", ""),

            "Matched Skills": ", ".join(
                job.get("matched_skills") or []
            ),

            "Potential Skill Gaps": ", ".join(
                job.get("missing_skills") or []
            )
        })

    st.download_button(

        "Download Complete Job Analytics (CSV)",

        data=export_csv(export_rows),

        file_name=(
            f"career_analytics_"
            f"{date.today().isoformat()}.csv"
        ),

        mime="text/csv",

        type="primary"

    )


st.divider()

st.caption(
    "AI Job Radar · Career Intelligence Platform"
)
