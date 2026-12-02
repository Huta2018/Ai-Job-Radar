import hashlib
import json
import streamlit as st

from datetime import date, datetime, timezone
from urllib.parse import urlparse


STATUSES = [
    "Saved",
    "Applied",
    "Interview",
    "Offer",
    "Rejected",
    "Withdrawn"
]


# ---------------------------------
# Initialize private session storage
# ---------------------------------

def get_applications():

    if "tracked_applications" not in st.session_state:

        st.session_state.tracked_applications = {}

    return st.session_state.tracked_applications


# ---------------------------------
# Generate stable job identifier
# ---------------------------------

def get_tracker_id(job):

    provider_id = str(
        job.get("job_id") or ""
    ).strip()

    if provider_id:

        identity = ["google_jobs", provider_id]

    else:

        identity = [
            "google_jobs",
            str(job.get("title") or "").strip().lower(),
            str(job.get("company_name") or "").strip().lower(),
            str(job.get("location") or "").strip().lower()
        ]

    payload = json.dumps(
        identity,
        ensure_ascii=False
    )

    return hashlib.sha256(
        payload.encode("utf-8")
    ).hexdigest()[:24]


# ---------------------------------
# Get application link
# ---------------------------------

def get_application_link(job):

    for option in job.get("apply_options") or []:

        link = option.get("link")

        if not isinstance(link, str):
            continue

        try:

            parsed = urlparse(link)

            if (
                parsed.scheme in ("http", "https")
                and parsed.netloc
            ):

                return link

        except ValueError:

            continue

    return ""


# ---------------------------------
# Save or record an application
# ---------------------------------

def track_job(job, status="Saved"):

    if status not in STATUSES:

        raise ValueError("Invalid application status.")

    applications = get_applications()

    tracker_id = get_tracker_id(job)

    now = datetime.now(
        timezone.utc
    ).isoformat()

    existing = applications.get(tracker_id)

    if existing is not None:

        # Saving an existing job does not reset
        # its application progress.

        if (
            status == "Applied"
            and existing["status"] == "Saved"
        ):

            update_application(
                tracker_id,
                status="Applied"
            )

        return tracker_id

    details = job.get(
        "detected_extensions"
    ) or {}

    applications[tracker_id] = {

        "id": tracker_id,

        "title": str(
            job.get("title") or "Unknown"
        ),

        "company": str(
            job.get("company_name") or "Unknown"
        ),

        "location": str(
            job.get("location") or "Not listed"
        ),

        "salary": details.get(
            "salary"
        ) or "Not listed",

        "employment_type": details.get(
            "schedule_type"
        ) or "Not listed",

        "work_arrangement": job.get(
            "work_arrangement", "Unknown"
        ),

        "match_score": float(
            job.get("match_score") or 0
        ),

        "description": str(
            job.get("description") or ""
        ),

        "application_link": get_application_link(job),

        "status": status,

        "saved_at": now,

        "updated_at": now,

        "applied_at": (
            date.today().isoformat()
            if status == "Applied"
            else ""
        ),

        "interview_date": "",

        "notes": ""
    }

    return tracker_id


# ---------------------------------
# Update application information
# ---------------------------------

def update_application(tracker_id, **changes):

    applications = get_applications()

    if tracker_id not in applications:

        return False

    allowed_fields = {
        "status",
        "notes",
        "applied_at",
        "interview_date"
    }

    changes = {
        key: value
        for key, value in changes.items()
        if key in allowed_fields
    }

    if (
        "status" in changes
        and changes["status"] not in STATUSES
    ):

        raise ValueError("Invalid application status.")

    record = applications[tracker_id]

    record.update(changes)

    if (
        record["status"] == "Applied"
        and not record.get("applied_at")
    ):

        record["applied_at"] = date.today().isoformat()

    record["updated_at"] = datetime.now(
        timezone.utc
    ).isoformat()

    return True


# ---------------------------------
# Remove a tracked application
# ---------------------------------

def remove_application(tracker_id):

    applications = get_applications()

    return applications.pop(
        tracker_id, None
    ) is not None


# ---------------------------------
# Retrieve tracked job status
# ---------------------------------

def get_tracked_status(job):

    applications = get_applications()

    record = applications.get(
        get_tracker_id(job)
    )

    return record["status"] if record else None
