# AI Job Radar

### AI-Powered Career Intelligence Platform

Developed by **Huta Raj Banjade, Ph.D.**

AI Job Radar is an end-to-end applied machine
learning application designed to help job seekers
discover relevant opportunities, understand skill
gaps, and prepare personalized job applications.

## Live Application

[Explore AI Job Radar](https://ai-job-radar-vdxjk3atvnqmmnmkueenyd.streamlit.app/)

The Interactive Demo allows visitors to explore
the matching engine using illustrative candidate
profiles and fictional job listings without
uploading a personal resume.

## Core Features

- Live job discovery using SerpAPI.
- PDF and DOCX resume processing.
- Hybrid NLP-based resume-job matching.
- Explainable similarity scores and skill analysis.
- Advanced location and employment preferences.
- Saved jobs and application tracking.
- AI-generated resume suggestions.
- Job-specific resume writing and cover letters.
- Editable Word document exports.
- Career analytics and skill intelligence.
- Interactive machine learning demonstration.
- Technical architecture and score simulator.

## Machine Learning Methodology

The ranking engine combines three complementary
methods:

| Component | Weight |
|---|---:|
| Semantic similarity | 50% |
| Skill coverage | 30% |
| TF-IDF cosine similarity | 20% |

The semantic component uses the pretrained
all-MiniLM-L6-v2 Sentence Transformer model
to generate 384-dimensional text embeddings.

Resume and job-description text are divided into
overlapping chunks. Semantic relevance is
calculated using cosine similarity between
normalized chunk embeddings.

The skill component uses dictionary-based NLP
and regular expressions to identify matching
skills and potential gaps.

The lexical component uses TF-IDF representations
with unigram and bigram features.

The final ranking score is:

```text
Score = 0.5 * Semantic
      + 0.3 * Skills
      + 0.2 * TF-IDF
```

Unavailable components are excluded and the
remaining weights are normalized.

These scores measure algorithmic relevance,
not hiring probability.

## System Architecture

```mermaid
flowchart TD
    A[Resume Upload] --> C[Text Processing]
    B[Job Retrieval] --> C
    C --> D[Semantic Embeddings]
    C --> E[Skill Extraction]
    C --> F[TF-IDF]
    D --> G[Hybrid Ranking]
    E --> G
    F --> G
    G --> H[Job Matches]
    H --> I[Career Analytics]
    H --> J[Application Tracker]
    H --> K[Resume Studio]
    K --> L[OpenAI API]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application backend |
| Streamlit | Interactive frontend |
| Sentence Transformers | Semantic embeddings |
| PyTorch | Transformer inference |
| Scikit-learn | TF-IDF and similarity |
| NumPy | Numerical computation |
| Pandas | Data analytics |
| SerpAPI | Live job retrieval |
| OpenAI API | Document generation |
| Supabase | Database and authentication foundation |
| GitHub | Source control |
| Streamlit Community Cloud | Deployment |

## Engineering Decisions

- Modular application architecture.
- Cached API job retrieval.
- Pagination and duplicate removal.
- Cached embedding model.
- Session-level ranking optimization.
- Graceful fallback when semantic inference
  is unavailable.
- Explicit API error handling.
- Session-based processing of personal resumes.

## Project Structure

```text
Ai-Job-Radar/
├── app.py
├── core/
│   ├── analytics.py
│   ├── auth.py
│   ├── branding.py
│   ├── demo.py
│   ├── fetchers.py
│   ├── job_ui.py
│   ├── navigation.py
│   ├── portfolio_style.py
│   ├── resume.py
│   ├── resume_studio.py
│   ├── scoring.py
│   ├── search.py
│   └── tracker.py
├── pages/
├── .streamlit/
└── requirements.txt
```

## Local Installation

```bash
git clone https://github.com/Huta2018/Ai-Job-Radar.git
cd Ai-Job-Radar
python -m pip install -r requirements.txt
```

Configure API credentials in the local
`.streamlit/secrets.toml` file:

```toml
SERP_API_KEY = "YOUR_SERPAPI_KEY"
OPENAI_API_KEY = "YOUR_OPENAI_KEY"
SUPABASE_URL = "YOUR_SUPABASE_URL"
SUPABASE_KEY = "YOUR_SUPABASE_ANON_KEY"
SUPABASE_AUTH_KEY = "YOUR_SUPABASE_PUBLIC_KEY"
```

Replace these placeholders with actual credentials.
Never commit real credentials to GitHub.

Run the application:

```bash
python -m streamlit run app.py
```

## Privacy and Limitations

- Resume and workspace data are primarily
  session-based.
- AI document generation sends resume text
  and job descriptions to OpenAI.
- Generated documents require human review.
- Skill gaps are based on detected text mentions.
- Career analytics describe retrieved job samples,
  not the entire employment market.
- Ranking weights are heuristic and have not
  been formally validated.
- Authentication and permanent user-specific
  storage remain under development.
- Live external API usage may incur costs.

## Project Status

Portfolio Beta — Version 3.0

This project demonstrates applied NLP, semantic
embeddings, explainable ranking, generative AI,
data analytics and end-to-end application
engineering.

## Developer

**Huta Raj Banjade, Ph.D.**

Applied AI | Machine Learning | NLP |
Scientific Computing

[GitHub Profile](https://github.com/Huta2018)
