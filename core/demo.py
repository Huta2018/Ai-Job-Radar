from copy import deepcopy


DEMO_PROFILES = {

    "Data Scientist": {
        "name": "Huta Raj Banjade",
        "experience": "5 years",
        "education": "M.S. Data Science",

        "resume": """
Huta Raj Banjade
Data Scientist

PROFESSIONAL SUMMARY

Data scientist with five years of experience
developing machine learning models, predictive
analytics solutions and data-driven products.

TECHNICAL SKILLS

Python, SQL, Pandas, NumPy, Scikit-learn,
PyTorch, Machine Learning, Deep Learning,
Statistics, AWS, Data Visualization,
XGBoost, A/B Testing and Time Series.

PROFESSIONAL EXPERIENCE

Developed predictive classification models
for customer behavior analysis.

Built machine learning pipelines using Python
and Scikit-learn.

Implemented neural network models using PyTorch.

Designed statistical experiments and evaluated
model performance using appropriate metrics.

Deployed analytical workflows using AWS.

Developed dashboards and communicated
findings to business stakeholders.

EDUCATION

Master of Science in Data Science.
"""
    },

    "Software Engineer": {
        "name": "Huta Raj Banjade",
        "experience": "4 years",
        "education": "B.S. Computer Science",

        "resume": """
Huta Raj Banjade
Software Engineer

PROFESSIONAL SUMMARY

Software engineer with four years of experience
building scalable backend services, web
applications and database-driven systems.

TECHNICAL SKILLS

Python, JavaScript, SQL, Docker, Git,
Linux, FastAPI, Flask, REST APIs,
CI/CD, AWS and Software Development.

PROFESSIONAL EXPERIENCE

Developed backend services using Python
and FastAPI.

Built REST APIs for database integration.

Implemented JavaScript interfaces for
internal business applications.

Containerized services using Docker.

Maintained automated testing and deployment
workflows using Git and CI/CD.

Optimized SQL queries and improved
application reliability.

EDUCATION

Bachelor of Science in Computer Science.
"""
    },

    "Research Scientist": {
        "name": "Huta Raj Banjade",
        "experience": "6 years",
        "education": "Ph.D. Computational Physics",

        "resume": """
Huta Raj Banjade
Computational Research Scientist

PROFESSIONAL SUMMARY

Research scientist specializing in computational
physics, materials science and scientific
machine learning.

TECHNICAL SKILLS

Python, Physics, DFT, Density Functional Theory,
Materials Science, Materials Informatics,
HPC, Scientific Computing, Molecular Dynamics,
Machine Learning, PyTorch, Graph Neural Networks,
NumPy and Linux.

RESEARCH EXPERIENCE

Performed density functional theory calculations
to investigate electronic and structural
properties of crystalline materials.

Developed graph neural networks for
materials property prediction.

Designed high-throughput scientific computing
workflows on HPC systems.

Applied machine learning to computational
materials discovery.

Analyzed simulation results using Python.

Collaborated with experimental researchers
and communicated scientific findings.

EDUCATION

Ph.D. in Computational Physics.
"""
    }
}


# ==========================================
# 2. Sample job dataset
# ==========================================

JOB_DATA = [

    (
        "Senior Data Scientist",
        "Demo Analytics Lab",
        "Python, SQL, Machine Learning, Statistics, "
        "Scikit-learn, XGBoost and AWS. Develop "
        "predictive models, evaluate experiments "
        "and communicate analytical findings."
    ),

    (
        "Machine Learning Engineer",
        "Demo AI Systems",
        "Python, PyTorch, Deep Learning, Docker, "
        "Kubernetes, MLOps and AWS. Build and "
        "deploy scalable machine learning models."
    ),

    (
        "Data Engineer",
        "Demo Data Platforms",
        "Python, SQL, PySpark, Apache Spark, "
        "Airflow, Databricks and ETL. Develop "
        "distributed data pipelines and reliable "
        "data processing infrastructure."
    ),

    (
        "Business Intelligence Analyst",
        "Demo Business Insights",
        "SQL, Tableau, Power BI, Excel, Data Analysis "
        "and Data Visualization. Develop dashboards "
        "and support business decision making."
    ),

    (
        "Backend Software Engineer",
        "Demo Software Labs",
        "Python, FastAPI, SQL, REST APIs, Docker, "
        "Git and Linux. Develop reliable backend "
        "services and database-driven applications."
    ),

    (
        "Full Stack Developer",
        "Demo Web Technologies",
        "JavaScript, Python, Flask, SQL, REST APIs "
        "and Git. Build user interfaces, backend "
        "services and integrated web applications."
    ),

    (
        "Cloud Infrastructure Engineer",
        "Demo Cloud Systems",
        "AWS, Docker, Kubernetes, Linux, Git and "
        "CI/CD. Maintain cloud infrastructure "
        "and automated deployment pipelines."
    ),

    (
        "Generative AI Engineer",
        "Demo Intelligent Systems",
        "Python, LLMs, RAG, LangChain, LangGraph, "
        "PyTorch, Transformers and FastAPI. Develop "
        "retrieval augmented generation systems."
    ),

    (
        "Computational Research Scientist",
        "Demo Research Institute",
        "Physics, Python, Density Functional Theory, "
        "DFT, HPC, Scientific Computing and "
        "Molecular Dynamics. Develop numerical "
        "simulations of physical systems."
    ),

    (
        "Materials Informatics Scientist",
        "Demo Materials Discovery",
        "Materials Science, Materials Informatics, "
        "Machine Learning, Python, Graph Neural "
        "Networks, DFT and PyTorch. Predict "
        "material properties using computational "
        "and machine learning methods."
    ),

    (
        "Applied AI Scientist",
        "Demo Applied Research",
        "Python, Machine Learning, Deep Learning, "
        "PyTorch, Statistics, AI Evaluation "
        "and Transformers. Develop and evaluate "
        "advanced artificial intelligence models."
    ),

    (
        "Clinical Data Scientist",
        "Demo Healthcare Research",
        "Python, SQL, Statistics, Machine Learning, "
        "Clinical Research, Healthcare Analytics "
        "and Medical Imaging. Analyze clinical "
        "datasets and develop predictive models."
    )
]


DEMO_JOBS = [

    {
        "job_id": f"demo_job_{index}",

        "title": title,

        "company_name": company,

        "location": "United States",

        "description": description,

        "work_arrangement": "Remote",

        "experience_level": "Unknown",

        "detected_extensions": {
            "schedule_type": "Full-time"
        },

        "apply_options": []

    }

    for index, (title, company, description)
    in enumerate(JOB_DATA, start=1)

]


def get_demo_profile(profile_name):

    return deepcopy(
        DEMO_PROFILES[profile_name]
    )


def get_demo_jobs():

    return deepcopy(DEMO_JOBS)
