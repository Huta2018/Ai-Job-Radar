# AI Job Radar

AI Job Radar is a job discovery tool designed to help users find relevant job opportunities based on their resume, skills, and search preferences.

The system collects job postings, compares them with the user's resume, and ranks the most relevant opportunities using natural language processing techniques.

---

## Features

- Job search using the SerpAPI Google Jobs engine  
- Resume upload and automatic text extraction  
- Job ranking based on resume similarity using TF-IDF and cosine similarity  
- Resume and cover letter assistance using language models  
- User feedback collection for improving job matching  

---

## Technology Stack

Frontend: Streamlit  
Backend: Python  
NLP: Scikit-learn  
Resume parsing: pdfminer  
Job data source: SerpAPI  
Language model tools: OpenAI API  
Database: Supabase  

---

## Project Structure

```
AI-Job-Radar
│
├── app.py
├── requirements.txt
├── core/
├── pages/
│   ├── 1_search.py
│   └── 2_results.py
└── .devcontainer/
```

---

## Installation

### Clone the repository

```
git clone https://github.com/YOUR_USERNAME/AI-Job-Radar.git
cd AI-Job-Radar
```

### Install dependencies

```
pip install -r requirements.txt
```

### Add API keys

Create a file called `.streamlit/secrets.toml`

```
SERPAPI_KEY = "your_serpapi_key"
OPENAI_API_KEY = "your_openai_key"
SUPABASE_URL = "your_supabase_url"
SUPABASE_KEY = "your_supabase_key"
```

### Run the application

```
streamlit run app.py
```

---

## How it Works

1. The user enters a job search query.
2. The user uploads a resume.
3. The system extracts text from the resume.
4. Job postings are retrieved using SerpAPI.
5. Resume similarity with job descriptions is calculated.
6. Jobs are ranked and displayed to the user.
7. Users can provide feedback on job matches.

---

## Future Improvements
- Improved resume and job matching score
- Improved job relevance scoring using large language models  
- Integration with LinkedIn or additional job APIs  
- Salary estimation and analytics  
- Email job alerts  
- Personalized job dashboards  
