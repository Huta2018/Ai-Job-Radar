import streamlit as st
import csv
import io

from datetime import date

from core.navigation import render_sidebar

from core.tracker import (
    STATUSES,
    get_applications,
    update_application,
    remove_application
)


# ---------------------------------
# Page Configuration
# ---------------------------------

st.set_page_config(
    page_title="Application Tracker | AI Job Radar",
    page_icon="📋",
    layout="wide"
)

render_sidebar()


# ---------------------------------
# Page Header
# ---------------------------------

st.markdown("""
<style>
.tracker-header {
    background: #102b50;
    color: white;
    padding: 1.5rem 2rem;
    border-radius: 16px;
    margin-bottom: 1.5rem;
}

.tracker-header h1 {
    color: white;
    margin: 0;
}

.tracker-header p {
    color: #e0eaf8;
    margin-bottom: 0;
}
</style>

<div class="tracker-header">
    <h1>📋 Application Tracker</h1>
    <p>
        Manage your opportunities and monitor
        your career progress.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------------------------
# Load tracked applications
# ---------------------------------

applications = get_applications()

records = list(applications.values())


# ---------------------------------
# Session storage disclosure
# ---------------------------------

st.info(
    "Your tracked jobs are stored in this browser "
    "session. Download a CSV backup before closing "
    "or refreshing your session."
)


# ---------------------------------
# Dashboard metrics
# ---------------------------------

st.subheader("Application Overview")

metrics = st.columns(3)

metrics[0].metric(
    "Total Tracked",
    len(records)
)

metrics[1].metric(
    "Saved Jobs",
    sum(
        record["status"] == "Saved"
        for record in records
    )
)

metrics[2].metric(
    "Active Applications",
    sum(
        record["status"] in ["Applied", "Interview"]
        for record in records
    )
)

status_columns = st.columns(6)

for column, status in zip(
    status_columns,
    STATUSES
):

    count = sum(
        record["status"] == status
        for record in records
    )

    column.metric(status, count)


# ---------------------------------
# Empty tracker
# ---------------------------------

if not records:

    st.divider()

    st.subheader("Start building your job pipeline")

    st.caption(
        "Save interesting jobs or mark opportunities "
        "as applied from your Job Matches page."
    )

    st.page_link(
        "pages/1_Search.py",
        label="Find Jobs",
        icon="🔍"
    )

    st.page_link(
        "pages/2_Results.py",
        label="View Job Matches",
        icon="🎯"
    )

    st.stop()


# ---------------------------------
# Application status chart
# ---------------------------------

st.divider()

with st.expander("Application Analytics"):

    counts = {
        status: sum(
            record["status"] == status
            for record in records
        )
        for status in STATUSES
    }

    st.bar_chart({
        "Status": list(counts.keys()),
        "Applications": list(counts.values())
    }, x="Status", y="Applications")


# ---------------------------------
# CSV Export
# ---------------------------------

def safe_csv_value(value):

    if not isinstance(value, str):
        return value

    # Prevent spreadsheet formula injection.
    if value.lstrip().startswith(
        ("=", "+", "-", "@")
    ):
        return "'" + value

    return value


export_fields = [
    "title",
    "company",
    "location",
    "salary",
    "employment_type",
    "work_arrangement",
    "match_score",
    "status",
    "saved_at",
    "applied_at",
    "interview_date",
    "updated_at",
    "application_link",
    "notes"
]

buffer = io.StringIO()

writer = csv.DictWriter(
    buffer,
    fieldnames=export_fields
)

writer.writeheader()

for record in records:

    writer.writerow({
        field: safe_csv_value(
            record.get(field, "")
        )
        for field in export_fields
    })

st.download_button(
    "Download Application History (CSV)",
    data=buffer.getvalue().encode("utf-8-sig"),
    file_name=(
        f"ai_job_radar_applications_"
        f"{date.today().isoformat()}.csv"
    ),
    mime="text/csv"
)


# ---------------------------------
# Search and filter applications
# ---------------------------------

st.divider()

st.subheader("My Job Applications")

col1, col2, col3 = st.columns(3)

with col1:

    keyword = st.text_input(
        "Search applications",
        placeholder="Job title or company"
    )

with col2:

    status_filter = st.selectbox(
        "Filter by status",
        ["All"] + STATUSES
    )

with col3:

    sort_by = st.selectbox(
        "Sort by",
        [
            "Recently Updated",
            "Highest AI Match",
            "Company Name"
        ]
    )


filtered = []

for record in records:

    searchable = (
        record["title"] + " "
        + record["company"] + " "
        + record["location"]
    ).lower()

    if (
        keyword.strip()
        and keyword.strip().lower() not in searchable
    ):

        continue

    if (
        status_filter != "All"
        and record["status"] != status_filter
    ):

        continue

    filtered.append(record)


if sort_by == "Highest AI Match":

    filtered.sort(
        key=lambda record: record["match_score"],
        reverse=True
    )

elif sort_by == "Company Name":

    filtered.sort(
        key=lambda record: record["company"].lower()
    )

else:

    filtered.sort(
        key=lambda record: record["updated_at"],
        reverse=True
    )


st.caption(
    f"Showing {len(filtered)} of "
    f"{len(records)} tracked opportunities"
)

if not filtered:

    st.info("No applications match your filters.")


# ---------------------------------
# Date parser
# ---------------------------------

def parse_date(value):

    try:

        return date.fromisoformat(value)

    except (ValueError, TypeError):

        return None


# ---------------------------------
# Display application cards
# ---------------------------------

for record in filtered:

    tracker_id = record["id"]

    with st.container(border=True):

        left, right = st.columns([4, 1])

        with left:

            st.markdown(
                f"### {record['title']}"
            )

            st.write(
                f"**Company:** {record['company']}"
            )

            st.caption(
                f"Location: {record['location']}"
            )

        with right:

            st.metric(
                "Saved AI Match",
                f"{record['match_score']:.1f}%"
            )

        st.write(
            f"**Current Status:** {record['status']}"
        )

        detail1, detail2, detail3 = st.columns(3)

        detail1.caption("Salary")

        detail1.write(record["salary"])

        detail2.caption("Employment Type")

        detail2.write(record["employment_type"])

        detail3.caption("Work Arrangement")

        detail3.write(record["work_arrangement"])

        if record.get("application_link"):

            st.link_button(
                "Open Application",
                record["application_link"]
            )

        # -------------------------
        # Update application
        # -------------------------

        with st.expander(
            "Manage Application"
        ):

            with st.form(
                f"application_form_{tracker_id}"
            ):

                status = st.selectbox(
                    "Application status",
                    STATUSES,
                    index=STATUSES.index(
                        record["status"]
                    )
                )

                date1, date2 = st.columns(2)

                with date1:

                    applied_date = st.date_input(
                        "Application date",
                        value=parse_date(
                            record.get("applied_at")
                        )
                    )

                with date2:

                    interview_date = st.date_input(
                        "Interview date",
                        value=parse_date(
                            record.get("interview_date")
                        )
                    )

                notes = st.text_area(
                    "Personal notes",
                    value=record.get("notes", ""),
                    placeholder=(
                        "Recruiter name, interview details, "
                        "follow-up plans..."
                    ),
                    height=120
                )

                submitted = st.form_submit_button(
                    "Save Changes",
                    type="primary"
                )

            if submitted:

                update_application(
                    tracker_id,
                    status=status,
                    applied_at=(
                        applied_date.isoformat()
                        if applied_date else ""
                    ),
                    interview_date=(
                        interview_date.isoformat()
                        if interview_date else ""
                    ),
                    notes=notes
                )

                st.rerun()

        # -------------------------
        # Full job description
        # -------------------------

        if record.get("description"):

            with st.expander(
                "Original Job Description"
            ):

                st.text(record["description"])

        # -------------------------
        # Delete confirmation
        # -------------------------

        with st.expander(
            "Remove Opportunity"
        ):

            confirmed = st.checkbox(
                "Confirm removal of this job",
                key=f"confirm_remove_{tracker_id}"
            )

            if st.button(
                "Remove Job",
                key=f"remove_{tracker_id}",
                disabled=not confirmed
            ):

                remove_application(tracker_id)

                st.rerun()


st.divider()

st.caption(
    "AI Job Radar · Application Management"
)
