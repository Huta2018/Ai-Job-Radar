import streamlit as st


def render_sidebar():

    with st.sidebar:

        st.markdown("## 🧭 AI Job Radar")

        st.caption("Career Intelligence Platform")

        st.divider()

        st.caption("DISCOVER")

        st.page_link(
            "app.py",
            label="Home",
            icon="🏠"
        )

        st.page_link(
            "pages/1_Search.py",
            label="Job Search",
            icon="🔍"
        )

        st.page_link(
            "pages/2_Results.py",
            label="Job Matches",
            icon="🎯"
        )

        st.divider()

        st.caption("MY WORKSPACE")

        st.page_link(
            "pages/3_Applied.py",
            label="Application Tracker",
            icon="📋"
        )

        st.page_link(
            "pages/5_Resume_Studio.py",
            label="Resume Studio",
            icon="📄"
        )

        st.page_link(
            "pages/4_account.py",
            label="My Account",
            icon="👤"
        )

        st.divider()

        st.caption("AI Job Radar · Version 2.0")
        st.caption("Intelligent Career Discovery")
