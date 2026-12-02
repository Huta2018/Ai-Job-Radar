import math
import streamlit as st

from html import escape


# ---------------------------------
# Shared job results styling
# ---------------------------------

def apply_job_styles():

    st.html("""
    <style>

    .job-match-ring {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        padding: 4px;
    }

    .job-match-label {
        font-size: 12px;
        opacity: 0.75;
        text-align: center;
        margin-top: 3px;
    }

    .job-skill-group {
        margin: 12px 0;
    }

    .job-skill-heading {
        font-size: 13px;
        font-weight: 650;
        margin-bottom: 8px;
    }

    .job-skill-tags {
        display: flex;
        flex-wrap: wrap;
        gap: 7px;
    }

    .job-skill-tag {
        display: inline-block;
        padding: 5px 10px;
        border-radius: 7px;
        font-size: 12px;
        font-weight: 550;
    }

    .job-skill-match {
        color: #15803D;
        background: rgba(22,163,74,0.10);
        border: 1px solid rgba(22,163,74,0.20);
    }

    .job-skill-gap {
        color: #B45309;
        background: rgba(217,119,6,0.10);
        border: 1px solid rgba(217,119,6,0.20);
    }

    @media (prefers-color-scheme: dark) {

        .job-skill-match {
            color: #86EFAC;
        }

        .job-skill-gap {
            color: #FCD34D;
        }

    }

    </style>
    """)


# ---------------------------------
# Circular AI match score
# ---------------------------------

def render_match_ring(score):

    try:

        score = float(score)

        if not math.isfinite(score):
            score = 0.0

    except (ValueError, TypeError):

        score = 0.0

    score = max(0.0, min(score, 100.0))

    radius = 40

    circumference = 2 * math.pi * radius

    filled = circumference * score / 100

    if score >= 70:

        color = "#16A34A"

    elif score >= 50:

        color = "#2563EB"

    else:

        color = "#64748B"

    st.html(f"""
    <div class="job-match-ring">

        <svg
            viewBox="0 0 110 110"
            width="100"
            role="img"
            aria-label="AI match score {score:.1f} percent"
        >

            <circle
                cx="55"
                cy="55"
                r="{radius}"
                fill="none"
                stroke="#94A3B8"
                stroke-opacity="0.18"
                stroke-width="8"
            />

            <circle
                cx="55"
                cy="55"
                r="{radius}"
                fill="none"
                stroke="{color}"
                stroke-width="8"
                stroke-linecap="round"
                stroke-dasharray="
                    {filled:.2f}
                    {circumference:.2f}
                "
                transform="rotate(-90 55 55)"
            />

            <text
                x="55"
                y="60"
                text-anchor="middle"
                font-size="21"
                font-weight="700"
                fill="{color}"
            >
                {score:.1f}%
            </text>

        </svg>

        <div class="job-match-label">
            AI Match Score
        </div>

    </div>
    """)


# ---------------------------------
# Render skill tags safely
# ---------------------------------

def render_skill_tags(
    skills,
    heading,
    variant="match",
    limit=8
):

    skills = [
        str(skill)
        for skill in (skills or [])
        if str(skill).strip()
    ]

    if not skills:

        return

    css_class = (
        "job-skill-match"
        if variant == "match"
        else "job-skill-gap"
    )

    displayed = skills[:limit]

    tags = "".join(

        f'<span class="job-skill-tag {css_class}">'
        f'{escape(skill)}</span>'

        for skill in displayed

    )

    remaining = len(skills) - len(displayed)

    if remaining > 0:

        tags += (
            '<span class="job-skill-tag">'
            f'+{remaining} more</span>'
        )

    st.html(f"""
    <div class="job-skill-group">

        <div class="job-skill-heading">
            {escape(heading)}
        </div>

        <div class="job-skill-tags">
            {tags}
        </div>

    </div>
    """)
