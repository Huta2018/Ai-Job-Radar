import streamlit as st
from core.auth import get_current_user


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

        st.page_link(
            "pages/7_Demo.py",
            label="Interactive Demo",
            icon="🚀"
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
            "pages/6_Career_Analytics.py",
            label="Career Analytics",
            icon="📊"
        )

        st.page_link(
            "pages/4_account.py",
            label="My Account",
            icon="👤"
        )

        st.divider()

        user = get_current_user()

        if user is not None:

            metadata = user.user_metadata or {}

            st.success(
                "Signed in as "
                + (
                    metadata.get("full_name")
                    or user.email
                    or "User"
                )
            )

        else:

            st.caption("Guest mode")

        st.divider()

        st.caption("AI Job Radar · Version 2.0")
        st.caption("Intelligent Career Discovery")
