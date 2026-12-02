import streamlit as st

from core.auth import get_current_user


def render_sidebar():

    with st.sidebar:

        # Application branding

        st.html("""
        <div style="padding: 12px 0 5px 0;">

            <div style="
                font-size: 24px;
                font-weight: 750;
                margin-bottom: 5px;
            ">
                🧭 AI Job Radar
            </div>

            <div style="
                font-size: 12px;
                opacity: 0.8;
            ">
                Your intelligent career companion
            </div>

        </div>
        """)

        st.divider()

        # Job discovery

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

        # Personal career workspace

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

        # Portfolio and technical information

        st.caption("EXPLORE PROJECT")

        st.page_link(
            "pages/7_Demo.py",
            label="Interactive Demo",
            icon="🚀"
        )

        st.page_link(
            "pages/8_Technology.py",
            label="Technology",
            icon="⚙️"
        )

        st.divider()

        # Authentication status

        user = get_current_user()

        if user is not None:

            metadata = user.user_metadata or {}

            st.caption(
                "Signed in as "
                + (
                    metadata.get("full_name")
                    or user.email
                    or "User"
                )
            )

        else:

            st.caption("Guest mode")

        # Developer attribution

        st.html("""
        <div style="
            padding-top: 15px;
            font-size: 12px;
            line-height: 1.7;
        ">

            <div style="opacity: 0.75;">
                Designed and developed by
            </div>

            <div style="
                font-weight: 650;
                font-size: 13px;
            ">
                Huta Raj Banjade, Ph.D.
            </div>

            <div style="
                opacity: 0.65;
                margin-top: 8px;
            ">
                Version 3.0 · Portfolio Beta
            </div>

        </div>
        """)
