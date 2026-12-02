import streamlit as st

from html import escape


def apply_portfolio_style():

    st.html("""
    <style>

    /* Consistent application layout */

    .block-container {
        max-width: 1400px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* Professional metric cards */

    [data-testid="stMetric"] {
        border: 1px solid rgba(127,145,170,0.25);
        border-radius: 14px;
        padding: 18px;
        min-height: 105px;
    }

    [data-testid="stMetricValue"] {
        font-weight: 700;
        letter-spacing: -0.5px;
    }

    [data-testid="stMetricLabel"] {
        font-size: 13px;
    }

    /* Buttons */

    .stButton button,
    .stDownloadButton button {
        border-radius: 9px;
        font-weight: 600;
        min-height: 42px;
    }

    /* Expandable sections */

    [data-testid="stExpander"] {
        border-radius: 12px;
    }

    /* Dashboard tables */

    [data-testid="stDataFrame"] {
        border-radius: 10px;
        overflow: hidden;
    }

    /* Tabs */

    [data-baseweb="tab"] {
        font-weight: 600;
        padding-left: 14px;
        padding-right: 14px;
    }

    /* Headings */

    h1, h2, h3 {
        letter-spacing: -0.4px;
    }

    /* Shared professional hero */

    .portfolio-hero {

        background: linear-gradient(
            135deg,
            #081B33,
            #102B50,
            #164B80
        );

        padding: 34px;
        border-radius: 18px;
        margin-bottom: 24px;
        color: white;
    }

    .portfolio-eyebrow {

        color: #93C5FD;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 2px;
        margin-bottom: 10px;
    }

    .portfolio-hero h1 {

        font-size: clamp(28px, 4vw, 40px);
        font-weight: 750;
        color: white !important;
        margin: 0 0 12px 0;
    }

    .portfolio-hero p {

        color: #CBD5E1 !important;
        font-size: 16px;
        line-height: 1.6;
        margin-bottom: 0;
    }

    /* Responsive appearance */

    @media (max-width: 700px) {

        .block-container {
            padding-top: 1.2rem;
            padding-left: 1rem;
            padding-right: 1rem;
        }

        .portfolio-hero {
            padding: 24px;
        }

        [data-testid="stMetric"] {
            padding: 12px;
            min-height: 90px;
        }

        [data-testid="stMetricValue"] {
            font-size: 24px;
        }

        [data-baseweb="tab-list"] {
            overflow-x: auto;
        }
    }

    </style>
    """)


def render_page_header(
    title,
    subtitle,
    eyebrow="AI JOB RADAR"
):

    st.html(f"""
    <div class="portfolio-hero">

        <div class="portfolio-eyebrow">
            {escape(eyebrow)}
        </div>

        <h1>{escape(title)}</h1>

        <p>{escape(subtitle)}</p>

    </div>
    """)
