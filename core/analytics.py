import csv
import io
import math

from collections import Counter
from statistics import mean, median

from core.scoring import extract_skills


# ---------------------------------
# Validate match scores
# ---------------------------------

def get_score(job):

    try:

        score = float(
            job.get("match_score", 0)
        )

        if not math.isfinite(score):
            return 0.0

        return max(0.0, min(score, 100.0))

    except (ValueError, TypeError):

        return 0.0


# ---------------------------------
# Calculate overall metrics
# ---------------------------------

def calculate_overview(jobs, threshold=70):

    scores = [
        get_score(job)
        for job in jobs
    ]

    if not scores:

        return {
            "total_jobs": 0,
            "average_score": 0,
            "median_score": 0,
            "highest_score": 0,
            "high_match_jobs": 0,
            "high_match_percentage": 0
        }

    high_matches = sum(
        score >= threshold
        for score in scores
    )

    return {
        "total_jobs": len(scores),

        "average_score": round(
            mean(scores), 2
        ),

        "median_score": round(
            median(scores), 2
        ),

        "highest_score": round(
            max(scores), 2
        ),

        "high_match_jobs": high_matches,

        "high_match_percentage": round(
            high_matches / len(scores) * 100,
            2
        )
    }


# ---------------------------------
# Match score distribution
# ---------------------------------

def calculate_score_distribution(jobs):

    distribution = {
        "0–19": 0,
        "20–39": 0,
        "40–59": 0,
        "60–79": 0,
        "80–100": 0
    }

    labels = list(distribution.keys())

    for job in jobs:

        score = get_score(job)

        index = min(
            int(score // 20),
            4
        )

        distribution[labels[index]] += 1

    return [
        {
            "Score Range": label,
            "Jobs": count
        }
        for label, count in distribution.items()
    ]


# ---------------------------------
# Skill demand and gap analysis
# ---------------------------------

def analyze_skills(jobs):

    demand = Counter()
    matched = Counter()
    missing = Counter()

    total = len(jobs)

    if not total:
        return []

    for job in jobs:

        description = str(
            job.get("description") or ""
        )

        job_skills = extract_skills(
            description
        )

        matched_skills = set(
            job.get("matched_skills") or []
        )

        missing_skills = set(
            job.get("missing_skills") or []
        )

        demand.update(job_skills)

        matched.update(
            matched_skills & job_skills
        )

        missing.update(
            missing_skills & job_skills
        )

    results = []

    for skill, count in demand.most_common():

        matched_count = matched[skill]

        missing_count = missing[skill]

        results.append({

            "Skill": skill,

            "Jobs Mentioning Skill": count,

            "Demand (%)": round(
                count / total * 100,
                1
            ),

            "Matching Jobs": matched_count,

            "Gap Jobs": missing_count,

            "Gap Frequency (%)": round(
                missing_count / total * 100,
                1
            ),

            "Resume Coverage (%)": round(
                matched_count / count * 100,
                1
            )
        })

    return results


# ---------------------------------
# Work arrangement distribution
# ---------------------------------

def analyze_work_arrangements(jobs):

    counts = Counter(
        job.get("work_arrangement") or "Unknown"
        for job in jobs
    )

    return [
        {
            "Work Arrangement": label,
            "Jobs": count
        }
        for label, count in counts.most_common()
    ]


# ---------------------------------
# Employment type distribution
# ---------------------------------

def analyze_employment_types(jobs):

    counts = Counter()

    for job in jobs:

        details = (
            job.get("detected_extensions") or {}
        )

        schedule = str(
            details.get("schedule_type")
            or "Unknown"
        )

        counts[schedule] += 1

    return [
        {
            "Employment Type": label,
            "Jobs": count
        }
        for label, count in counts.most_common()
    ]


# ---------------------------------
# Experience level distribution
# ---------------------------------

def analyze_experience_levels(jobs):

    counts = Counter(
        job.get("experience_level") or "Unknown"
        for job in jobs
    )

    return [
        {
            "Experience Level": label,
            "Jobs": count
        }
        for label, count in counts.most_common()
    ]


# ---------------------------------
# Company-level analytics
# ---------------------------------

def analyze_companies(jobs):

    groups = {}

    for job in jobs:

        company = str(
            job.get("company_name") or "Unknown"
        ).strip()

        groups.setdefault(
            company, []
        ).append(get_score(job))

    results = []

    for company, scores in groups.items():

        results.append({

            "Company": company,

            "Jobs": len(scores),

            "Average Match (%)": round(
                mean(scores), 1
            ),

            "Best Match (%)": round(
                max(scores), 1
            )
        })

    return sorted(
        results,
        key=lambda item: (
            item["Average Match (%)"],
            item["Best Match (%)"]
        ),
        reverse=True
    )


# ---------------------------------
# Salary availability
# ---------------------------------

def analyze_salary(jobs):

    disclosed = []

    for job in jobs:

        details = (
            job.get("detected_extensions") or {}
        )

        salary = details.get("salary")

        if not salary:

            continue

        salary = str(salary).strip()

        if salary.lower() in (
            "",
            "unknown",
            "not listed",
            "n/a"
        ):

            continue

        disclosed.append({

            "Job Title": str(
                job.get("title") or "Unknown"
            ),

            "Company": str(
                job.get("company_name") or "Unknown"
            ),

            "Location": str(
                job.get("location") or "Unknown"
            ),

            "Reported Salary": salary,

            "AI Match (%)": get_score(job)
        })

    return sorted(
        disclosed,
        key=lambda item: item["AI Match (%)"],
        reverse=True
    )


# ---------------------------------
# Application pipeline analytics
# ---------------------------------

def analyze_applications(records):

    statuses = [
        "Saved",
        "Applied",
        "Interview",
        "Offer",
        "Rejected",
        "Withdrawn"
    ]

    counts = Counter(
        record.get("status", "Saved")
        for record in records
    )

    return [
        {
            "Status": status,
            "Applications": counts[status]
        }
        for status in statuses
    ]


# ---------------------------------
# Data-driven career recommendations
# ---------------------------------

def generate_recommendations(
    overview,
    skills,
    threshold=70
):

    recommendations = []

    if not overview["total_jobs"]:
        return recommendations

    high_percentage = overview[
        "high_match_percentage"
    ]

    recommendations.append(

        f"{high_percentage:.1f}% of the analyzed "
        f"jobs reached your selected match "
        f"threshold of {threshold}."

    )

    strengths = sorted(
        [
            skill for skill in skills
            if skill["Matching Jobs"] > 0
        ],
        key=lambda item: item["Matching Jobs"],
        reverse=True
    )[:5]

    if strengths:

        names = ", ".join(
            skill["Skill"]
            for skill in strengths
        )

        recommendations.append(

            "Emphasize these frequently mentioned "
            "skills that are also detected in your "
            f"resume: {names}."

        )

    gaps = sorted(
        [
            skill for skill in skills
            if skill["Gap Jobs"] > 0
        ],
        key=lambda item: item["Gap Jobs"],
        reverse=True
    )[:5]

    if gaps:

        for skill in gaps:

            recommendations.append(

                f"Review {skill['Skill']}: "
                f"it appears in "
                f"{skill['Gap Frequency (%)']:.1f}% "
                "of analyzed jobs but was not "
                "detected in your resume. "
                "Check whether relevant experience "
                "is missing from the resume or "
                "whether further learning is needed."

            )

    if overview["high_match_jobs"] == 0:

        recommendations.append(

            "No jobs reached your selected threshold. "
            "Consider refining your target role, "
            "reviewing the resume, or using a "
            "broader job search."

        )

    return recommendations


# ---------------------------------
# Secure CSV export
# ---------------------------------

def safe_csv_value(value):

    if isinstance(value, str):

        if value.lstrip().startswith(
            ("=", "+", "-", "@")
        ):

            return "'" + value

    return value


def export_csv(records):

    if not records:
        return b""

    buffer = io.StringIO()

    writer = csv.DictWriter(
        buffer,
        fieldnames=list(records[0].keys())
    )

    writer.writeheader()

    for record in records:

        writer.writerow({

            key: safe_csv_value(value)

            for key, value in record.items()

        })

    return buffer.getvalue().encode(
        "utf-8-sig"
    )
