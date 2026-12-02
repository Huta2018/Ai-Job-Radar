
import requests
import streamlit as st


SERPAPI_URL = "https://serpapi.com/search"


def normalize_text(value):
    """
    Normalize text for duplicate detection.
    """
    return " ".join(str(value or "").lower().split())


def remove_duplicate_jobs(jobs):
    """
    Remove duplicate job listings.
    """

    unique_jobs = []
    seen = set()

    for job in jobs:

        key = (
            normalize_text(job.get("title")),
            normalize_text(job.get("company_name")),
            normalize_text(job.get("location"))
        )

        if not any(key):
            continue

        if key not in seen:
            seen.add(key)
            unique_jobs.append(job)

    return unique_jobs


@st.cache_data(ttl=3600, max_entries=100, show_spinner=False)
def fetch_google_jobs(
    query: str,
    location: str,
    country_code: str,
    api_key: str,
    max_pages: int = 5,
    max_jobs: int = 50
):
    """
    Fetch jobs from SerpAPI Google Jobs.

    Results are cached for one hour.
    """

    if not query.strip():
        raise ValueError("Please enter a job title.")

    if not api_key:
        raise ValueError("SerpAPI key is missing.")

    if max_pages < 1 or max_jobs < 1:
        raise ValueError("Search limits must be positive.")

    base_params = {
        "engine": "google_jobs",
        "q": query.strip(),
        "location": location,
        "gl": country_code.lower(),
        "hl": "en",
        "api_key": api_key
    }

    all_jobs = []
    next_token = None
    seen_tokens = set()

    for page in range(max_pages):

        params = base_params.copy()

        if next_token:
            params["next_page_token"] = next_token

        try:

            response = requests.get(
                SERPAPI_URL,
                params=params,
                timeout=30
            )

            response.raise_for_status()

            data = response.json()

        except requests.exceptions.Timeout:
            raise RuntimeError(
                "Job search timed out. Please try again."
            ) from None

        except requests.exceptions.HTTPError:

            status = response.status_code

            if status == 429:
                message = "API request or credit limit reached."

            elif status in (401, 403):
                message = "Please check your SerpAPI credentials."

            else:
                try:
                    detail = response.json().get("error", "")
                except ValueError:
                    detail = ""

                detail = str(detail or "No additional details provided.")

                # Never display the API credential.
                if api_key:
                    detail = detail.replace(api_key, "[REDACTED]")

                message = (
                    f"Job search failed (HTTP {status}) "
                    f"on page {page + 1}. "
                    f"Details: {detail[:500]}"
                )

            raise RuntimeError(message) from None

        except requests.exceptions.RequestException:
            raise RuntimeError(
                "Unable to connect to the job search service."
            ) from None

        except ValueError:
            raise RuntimeError(
                "The job search service returned an invalid response."
            ) from None

        if data.get("error"):
            raise RuntimeError(
                "SerpAPI reported an error. "
                "Check your API dashboard and available credits."
            )

        new_jobs = data.get("jobs_results", [])

        if not new_jobs:
            break

        all_jobs.extend(new_jobs)

        all_jobs = remove_duplicate_jobs(all_jobs)

        if len(all_jobs) >= max_jobs:
            break

        next_token = data.get(
            "serpapi_pagination", {}
        ).get("next_page_token")

        if not next_token or next_token in seen_tokens:
            break

        seen_tokens.add(next_token)

    return all_jobs[:max_jobs]
