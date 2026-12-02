import streamlit as st
import re
import math


COUNTRIES = [
    ("United States", "us"),
    ("Canada", "ca"),
    ("United Kingdom", "uk"),
    ("Australia", "au"),
    ("Germany", "de"),
    ("Netherlands", "nl"),
    ("India", "in"),
    ("Singapore", "sg")
]


def get_index(options, current, default=0):

    try:
        return options.index(current)
    except ValueError:
        return default


def render_search_form(form_key="advanced_search"):

    existing_resume = st.session_state.get(
        "resume_bytes"
    )

    if existing_resume:

        st.success(
            "Your previously uploaded resume "
            "is available for this session."
        )

    st.caption(
        "Customize your search based on your "
        "career goals and preferences."
    )

    with st.form(form_key):

        resume_file = st.file_uploader(
            "Upload your resume (PDF or DOCX)",
            type=["pdf", "docx"]
        )

        reuse_resume = st.checkbox(
            "Reuse previously uploaded resume",
            value=bool(existing_resume),
            disabled=not bool(existing_resume)
        )

        role = st.text_input(
            "Target job role",
            placeholder="e.g., Machine Learning Scientist",
            value=st.session_state.get(
                "query", ""
            )
        )

        col1, col2 = st.columns(2)

        with col1:

            country = st.selectbox(
                "Country",
                COUNTRIES,
                format_func=lambda x: x[0],
                index=next(
                    (
                        i for i, c in enumerate(COUNTRIES)
                        if c[1] == st.session_state.get(
                            "country_code"
                        )
                    ),
                    0
                )
            )

        with col2:

            location = st.text_input(
                "City or state (optional)",
                placeholder="e.g., Baltimore, Maryland",
                value=st.session_state.get(
                    "search_city", ""
                )
            )

        work_options = [
            "Any",
            "Remote",
            "Hybrid",
            "On-site"
        ]

        work_arrangement = st.radio(
            "Work arrangement",
            work_options,
            index=get_index(
                work_options,
                st.session_state.get(
                    "work_arrangement", "Any"
                )
            ),
            horizontal=True
        )

        col3, col4 = st.columns(2)

        employment_options = [
            "Any",
            "Full-time",
            "Part-time",
            "Contract",
            "Internship",
            "Temporary"
        ]

        experience_options = [
            "Any",
            "Entry level",
            "Mid-level",
            "Senior level",
            "Lead",
            "Director"
        ]

        with col3:

            employment_type = st.selectbox(
                "Employment type",
                employment_options,
                index=get_index(
                    employment_options,
                    st.session_state.get(
                        "employment_type", "Any"
                    )
                )
            )

        with col4:

            experience_level = st.selectbox(
                "Experience level",
                experience_options,
                index=get_index(
                    experience_options,
                    st.session_state.get(
                        "experience_level", "Any"
                    )
                )
            )

        col5, col6 = st.columns(2)

        date_options = [
            "Any time",
            "Past 24 hours",
            "Past 3 days",
            "Past week",
            "Past month"
        ]

        with col5:

            date_posted = st.selectbox(
                "Date posted",
                date_options,
                index=get_index(
                    date_options,
                    st.session_state.get(
                        "date_posted", "Any time"
                    )
                )
            )

        with col6:

            job_limits = [10, 20, 30, 50, 100]

            max_jobs = st.selectbox(
                "Maximum job results",
                job_limits,
                index=get_index(
                    job_limits,
                    st.session_state.get(
                        "max_jobs", 50
                    ),
                    3
                ),
                help=(
                    "Higher limits may consume more "
                    "job search API credits."
                )
            )

        include_unknown = st.checkbox(
            "Include jobs with unspecified filter details",
            value=st.session_state.get(
                "include_unknown", True
            ),
            help=(
                "Keep jobs when the employer has not "
                "clearly specified the requested preference."
            )
        )

        submitted = st.form_submit_button(
            "Find Matching Jobs",
            type="primary",
            use_container_width=True
        )

    if not submitted:
        return

    if not role.strip():

        st.warning("Please enter a target job role.")
        return

    if resume_file is not None:

        resume_bytes = resume_file.getvalue()

    elif reuse_resume and existing_resume:

        resume_bytes = existing_resume

    else:

        resume_bytes = None

    if not resume_bytes:

        st.warning(
            "Please upload a nonempty resume."
        )
        return

    search_location = (
        f"{location.strip()}, {country[0]}"
        if location.strip()
        else country[0]
    )

    search_terms = [role.strip()]

    if work_arrangement != "Any":

        search_terms.append(work_arrangement)

    if employment_type != "Any":

        search_terms.append(employment_type)

    if experience_level != "Any":

        search_terms.append(experience_level)

    st.session_state.update({

        "query": role.strip(),

        "search_query": " ".join(search_terms),

        "country_name": country[0],

        "country_code": country[1],

        "search_city": location.strip(),

        "search_location": search_location,

        "work_arrangement": work_arrangement,

        "employment_type": employment_type,

        "experience_level": experience_level,

        "date_posted": date_posted,

        "max_jobs": max_jobs,

        "max_pages": math.ceil(max_jobs / 10),

        "include_unknown": include_unknown,

        "resume_bytes": resume_bytes

    })

    st.switch_page("pages/2_Results.py")


# ==========================================
# Local job preference filtering
# ==========================================

def normalize(value):

    return str(value or "").lower().replace(
        "-", " "
    )


def detect_work_arrangement(job):

    details = job.get("detected_extensions") or {}

    location = normalize(job.get("location"))

    title = normalize(job.get("title"))

    description = normalize(
        job.get("description")
    )

    metadata = f"{title} {location}"

    if "hybrid" in metadata:

        return "Hybrid"

    if re.search(
        r"\b(on site|onsite|in office|in person)\b",
        metadata
    ):

        return "On-site"

    if (
        details.get("work_from_home") is True
        or location.strip() == "anywhere"
        or re.search(
            r"\b(remote|work from home|fully remote)\b",
            metadata
        )
    ):

        return "Remote"

    if re.search(
        r"\bhybrid (work|role|position|schedule)\b",
        description
    ):

        return "Hybrid"

    if re.search(
        r"\b(fully remote|100% remote|remote position)\b",
        description
    ):

        return "Remote"

    if re.search(
        r"\b(on site position|onsite position|"
        r"must work on site|in office position)\b",
        description
    ):

        return "On-site"

    return "Unknown"


def detect_experience_level(job):

    title = normalize(job.get("title"))

    patterns = [
        ("Director", r"\b(director|head of)\b"),
        ("Lead", r"\b(lead|principal|staff)\b"),
        ("Senior level", r"\b(senior|sr)\b"),
        ("Entry level", r"\b(junior|jr|entry level|associate)\b"),
        ("Mid-level", r"\b(mid level|intermediate)\b")
    ]

    for level, pattern in patterns:

        if re.search(pattern, title):

            return level

    return "Unknown"


def posted_hours(value):

    text = normalize(value)

    if text in ["today", "just posted", "just now"]:

        return 0

    if text == "yesterday":

        return 24

    match = re.search(
        r"(\d+)\s*(minute|hour|day|week|month)",
        text
    )

    if not match:
        return None

    amount = int(match.group(1))

    unit = match.group(2)

    multipliers = {
        "minute": 1 / 60,
        "hour": 1,
        "day": 24,
        "week": 168,
        "month": 720
    }

    return amount * multipliers[unit]


def filter_jobs(jobs, preferences):

    filtered = []

    work = preferences.get(
        "work_arrangement", "Any"
    )

    employment = preferences.get(
        "employment_type", "Any"
    )

    experience = preferences.get(
        "experience_level", "Any"
    )

    date = preferences.get(
        "date_posted", "Any time"
    )

    include_unknown = preferences.get(
        "include_unknown", True
    )

    date_limits = {
        "Past 24 hours": 24,
        "Past 3 days": 72,
        "Past week": 168,
        "Past month": 720
    }

    employment_patterns = {
        "Full-time": r"\bfull\s*time\b",
        "Part-time": r"\bpart\s*time\b",
        "Contract": r"\b(contract|contractor)\b",
        "Internship": r"\b(intern|internship)\b",
        "Temporary": r"\btemporary\b"
    }

    for original_job in jobs:

        job = original_job.copy()

        details = job.get(
            "detected_extensions"
        ) or {}

        detected_work = detect_work_arrangement(job)

        detected_level = detect_experience_level(job)

        schedule = normalize(
            details.get("schedule_type")
        )

        hours = posted_hours(
            details.get("posted_at")
        )

        unknown_filters = []

        # Work arrangement

        if work != "Any":

            if detected_work == "Unknown":

                if not include_unknown:
                    continue

                unknown_filters.append(
                    "Work arrangement"
                )

            elif detected_work != work:

                continue

        # Employment type

        if employment != "Any":

            if not schedule:

                if not include_unknown:
                    continue

                unknown_filters.append(
                    "Employment type"
                )

            elif not re.search(
                employment_patterns[employment],
                schedule
            ):

                continue

        # Experience level

        if experience != "Any":

            if detected_level == "Unknown":

                if not include_unknown:
                    continue

                unknown_filters.append(
                    "Experience level"
                )

            elif detected_level != experience:

                continue

        # Posting date

        if date in date_limits:

            if hours is None:

                if not include_unknown:
                    continue

                unknown_filters.append(
                    "Posting date"
                )

            elif hours > date_limits[date]:

                continue

        job["work_arrangement"] = detected_work

        job["experience_level"] = detected_level

        job["unknown_preferences"] = unknown_filters

        filtered.append(job)

    return filtered
