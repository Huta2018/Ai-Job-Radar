
import re
import numpy as np
import streamlit as st

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ---------------------------------
# Configuration
# ---------------------------------

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

SEMANTIC_WEIGHT = 0.50
SKILL_WEIGHT = 0.30
TFIDF_WEIGHT = 0.20


# ---------------------------------
# Skill Dictionary
# ---------------------------------

SKILL_ALIASES = {

    # Programming
    "Python": ["python"],
    "SQL": ["sql"],
    "Java": ["java"],
    "JavaScript": ["javascript"],
    "C++": ["c++"],
    "R Programming": ["r programming", "r language"],
    "Bash": ["bash", "shell scripting"],

    # AI and Machine Learning
    "Machine Learning": ["machine learning"],
    "Deep Learning": ["deep learning"],
    "Generative AI": ["generative ai", "genai"],
    "LLMs": [
        "llm",
        "llms",
        "large language model",
        "large language models"
    ],
    "NLP": [
        "nlp",
        "natural language processing"
    ],
    "Computer Vision": ["computer vision"],
    "RAG": [
        "rag",
        "retrieval augmented generation",
        "retrieval-augmented generation"
    ],
    "Transformers": ["transformers"],
    "Fine-Tuning": ["fine-tuning", "fine tuning"],
    "AI Evaluation": [
        "ai evaluation",
        "model evaluation",
        "llm evaluation"
    ],
    "Agentic AI": ["agentic ai", "ai agents"],
    "Reinforcement Learning": [
        "reinforcement learning"
    ],

    # ML Frameworks
    "PyTorch": ["pytorch"],
    "TensorFlow": ["tensorflow"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "XGBoost": ["xgboost"],
    "LangChain": ["langchain"],
    "LangGraph": ["langgraph"],
    "Hugging Face": ["hugging face", "huggingface"],

    # Data Engineering
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "PySpark": ["pyspark"],
    "Apache Spark": ["apache spark", "spark"],
    "Airflow": ["airflow"],
    "Databricks": ["databricks"],
    "ETL": ["etl", "elt"],
    "Data Pipelines": ["data pipeline", "data pipelines"],
    "Data Engineering": ["data engineering"],
    "Snowflake": ["snowflake"],
    "Delta Lake": ["delta lake"],

    # Cloud and MLOps
    "AWS": ["aws", "amazon web services"],
    "Azure": ["azure"],
    "GCP": ["gcp", "google cloud platform"],
    "Docker": ["docker"],
    "Kubernetes": ["kubernetes", "k8s"],
    "MLflow": ["mlflow"],
    "MLOps": ["mlops"],
    "FastAPI": ["fastapi"],
    "Flask": ["flask"],
    "REST APIs": ["rest api", "restful api", "rest apis"],
    "Git": ["git"],
    "Linux": ["linux"],
    "CI/CD": ["ci/cd", "continuous integration"],

    # Analytics
    "Statistics": ["statistics", "statistical analysis"],
    "Data Visualization": ["data visualization"],
    "Tableau": ["tableau"],
    "Power BI": ["power bi"],
    "Excel": ["excel", "microsoft excel"],
    "A/B Testing": ["a/b testing", "ab testing"],
    "Time Series": ["time series", "time-series"],

    # Scientific Computing
    "Physics": ["physics"],
    "DFT": [
        "dft",
        "density functional theory"
    ],
    "Materials Informatics": ["materials informatics"],
    "Materials Science": ["materials science"],
    "HPC": [
        "hpc",
        "high performance computing",
        "high-performance computing"
    ],
    "Scientific Computing": ["scientific computing"],
    "Molecular Dynamics": ["molecular dynamics"],
    "Graph Neural Networks": [
        "gnn",
        "gnns",
        "graph neural network",
        "graph neural networks"
    ],

    # Healthcare
    "Clinical Research": ["clinical research"],
    "Bioinformatics": ["bioinformatics"],
    "Medical Imaging": ["medical imaging"],
    "Healthcare Analytics": ["healthcare analytics"],

    # Business and Professional Skills
    "Project Management": ["project management"],
    "Communication": ["communication"],
    "Leadership": ["leadership"],
    "Financial Analysis": ["financial analysis"],
    "Customer Service": ["customer service"],
    "Data Analysis": ["data analysis"]
}


# ---------------------------------
# Load Semantic Model
# ---------------------------------

@st.cache_resource(show_spinner=False)
def load_embedding_model():

    from sentence_transformers import SentenceTransformer

    return SentenceTransformer(
        MODEL_NAME,
        device="cpu"
    )


# ---------------------------------
# Extract Skills
# ---------------------------------

def extract_skills(text):

    text = str(text or "").lower()

    detected_skills = set()

    for skill, aliases in SKILL_ALIASES.items():

        for alias in aliases:

            pattern = (
                r"(?<!\w)"
                + re.escape(alias.lower())
                + r"(?!\w)"
            )

            if re.search(pattern, text):

                detected_skills.add(skill)
                break

    return detected_skills


# ---------------------------------
# Skill Matching
# ---------------------------------

def calculate_skill_match(
    resume_skills,
    job_skills
):

    matched = resume_skills.intersection(job_skills)

    missing = job_skills.difference(resume_skills)

    if not job_skills:

        score = None

    else:

        score = (
            len(matched) / len(job_skills)
        ) * 100

    return {
        "skill_score": score,
        "matched_skills": sorted(matched),
        "missing_skills": sorted(missing)
    }


# ---------------------------------
# Split Long Documents
# ---------------------------------

def split_text(
    text,
    chunk_size=100,
    overlap=20
):

    words = str(text or "").split()

    if not words:
        return []

    step = chunk_size - overlap

    chunks = []

    for start in range(0, len(words), step):

        chunk = words[start:start + chunk_size]

        chunks.append(" ".join(chunk))

        if start + chunk_size >= len(words):
            break

    return chunks


# ---------------------------------
# Semantic Similarity
# ---------------------------------

def calculate_semantic_scores(
    resume_text,
    descriptions
):

    model = load_embedding_model()

    resume_chunks = split_text(resume_text)

    if not resume_chunks:

        return np.zeros(len(descriptions))

    resume_embeddings = model.encode(
        resume_chunks,
        normalize_embeddings=True,
        convert_to_numpy=True,
        show_progress_bar=False
    )

    semantic_scores = []

    for description in descriptions:

        job_chunks = split_text(description)

        if not job_chunks:

            semantic_scores.append(0.0)
            continue

        job_embeddings = model.encode(
            job_chunks,
            normalize_embeddings=True,
            convert_to_numpy=True,
            show_progress_bar=False
        )

        similarity_matrix = (
            job_embeddings @ resume_embeddings.T
        )

        best_chunk_scores = np.max(
            similarity_matrix,
            axis=1
        )

        score = np.mean(best_chunk_scores) * 100

        semantic_scores.append(
            float(np.clip(score, 0, 100))
        )

    return np.array(semantic_scores)


# ---------------------------------
# TF-IDF Similarity
# ---------------------------------

def calculate_tfidf_scores(
    resume_text,
    descriptions
):

    try:

        documents = [resume_text] + descriptions

        vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2),
            sublinear_tf=True
        )

        matrix = vectorizer.fit_transform(documents)

        scores = cosine_similarity(
            matrix[0:1],
            matrix[1:]
        ).flatten()

        return scores * 100

    except ValueError:

        return np.zeros(len(descriptions))


# ---------------------------------
# Hybrid Job Ranking
# ---------------------------------



# ---------------------------------
# Hybrid Job Ranking
# ---------------------------------

@st.cache_data(
    ttl=1800,
    max_entries=20,
    show_spinner=False
)

def rank_jobs(resume_text, jobs):

    if not jobs:
        return []

    descriptions = [
        str(job.get("description") or "")
        for job in jobs
    ]

    tfidf_scores = calculate_tfidf_scores(
        resume_text,
        descriptions
    )

    # Semantic scoring with fallback
    try:

        semantic_scores = calculate_semantic_scores(
            resume_text,
            descriptions
        )

        semantic_available = True

    except Exception:

        semantic_scores = np.zeros(len(jobs))

        semantic_available = False

    resume_skills = extract_skills(resume_text)

    ranked_jobs = []

    for index, original_job in enumerate(jobs):

        job = original_job.copy()

        description = descriptions[index]

        if not description.strip():

            job.update({
                "match_score": 0.0,
                "semantic_score": None,
                "skill_score": None,
                "tfidf_score": 0.0,
                "matched_skills": [],
                "missing_skills": [],
                "scoring_method": "Insufficient job data"
            })

            ranked_jobs.append(job)

            continue

        job_skills = extract_skills(description)

        skill_result = calculate_skill_match(
            resume_skills,
            job_skills
        )

        skill_score = skill_result["skill_score"]

        tfidf_score = float(tfidf_scores[index])

        semantic_score = (
            float(semantic_scores[index])
            if semantic_available
            else None
        )

        weighted_score = (
            TFIDF_WEIGHT * tfidf_score
        )

        total_weight = TFIDF_WEIGHT

        if semantic_score is not None:

            weighted_score += (
                SEMANTIC_WEIGHT * semantic_score
            )

            total_weight += SEMANTIC_WEIGHT

        if skill_score is not None:

            weighted_score += (
                SKILL_WEIGHT * skill_score
            )

            total_weight += SKILL_WEIGHT

        final_score = (
            weighted_score / total_weight
        )

        job["match_score"] = round(
            float(np.clip(final_score, 0, 100)),
            2
        )

        job["semantic_score"] = (
            round(semantic_score, 2)
            if semantic_score is not None
            else None
        )

        job["skill_score"] = (
            round(skill_score, 2)
            if skill_score is not None
            else None
        )

        job["tfidf_score"] = round(
            tfidf_score,
            2
        )

        job["matched_skills"] = (
            skill_result["matched_skills"]
        )

        job["missing_skills"] = (
            skill_result["missing_skills"]
        )

        job["scoring_method"] = (
            "Hybrid AI"
            if semantic_available
            else "Keyword and skill fallback"
        )

        ranked_jobs.append(job)

    return sorted(
        ranked_jobs,
        key=lambda job: job["match_score"],
        reverse=True
    )
