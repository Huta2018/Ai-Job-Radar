import streamlit as st


def apply_branding():

    st.html("""
    <style>

    /* Main application layout */

    .block-container {
        max-width: 1400px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* Hero section */

    .radar-hero {
        background: linear-gradient(
            135deg,
            #081B33 0%,
            #102B50 55%,
            #164B80 100%
        );

        border-radius: 22px;
        padding: 52px 44px;
        margin-bottom: 28px;
        color: white;
        overflow: hidden;
        border: 1px solid rgba(255,255,255,0.08);
    }

    .radar-brand {
        font-size: 20px;
        font-weight: 700;
        color: #FFFFFF;
        margin-bottom: 30px;
    }

    .radar-eyebrow {
        color: #93C5FD;
        font-size: 12px;
        letter-spacing: 2.5px;
        font-weight: 700;
        margin-bottom: 14px;
    }

    .radar-hero h1 {
        color: #FFFFFF !important;
        font-size: clamp(32px, 4vw, 54px);
        line-height: 1.15;
        letter-spacing: -1.5px;
        font-weight: 800;
        max-width: 850px;
        margin-bottom: 18px;
        padding: 0;
    }

    .radar-hero p {
        color: #CBD5E1 !important;
        font-size: 17px;
        line-height: 1.7;
        max-width: 780px;
    }

    .radar-version {
        display: inline-block;
        color: #BFDBFE;
        background: rgba(96,165,250,0.12);
        border: 1px solid rgba(147,197,253,0.25);
        padding: 6px 13px;
        border-radius: 20px;
        font-size: 11px;
        letter-spacing: 1px;
        margin-top: 16px;
    }

    /* Technical capability metrics */

    .radar-stats {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 16px;
        margin: 24px 0;
    }

    .radar-stat {
        border: 1px solid rgba(127,145,170,0.28);
        border-radius: 14px;
        padding: 22px 14px;
        text-align: center;
    }

    .radar-stat-value {
        font-size: 32px;
        font-weight: 800;
        color: #3B82F6;
    }

    .radar-stat-label {
        font-size: 13px;
        opacity: 0.8;
        margin-top: 4px;
    }

    /* Section headings */

    .radar-section {
        margin: 38px 0 20px;
        text-align: center;
    }

    .radar-section h2 {
        font-size: 30px;
        font-weight: 750;
        letter-spacing: -0.5px;
        margin-bottom: 5px;
    }

    .radar-section p {
        opacity: 0.75;
        font-size: 15px;
    }

    /* Product feature cards */

    .radar-feature-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 18px;
        margin-bottom: 30px;
    }

    .radar-feature {
        border: 1px solid rgba(127,145,170,0.3);
        border-radius: 16px;
        padding: 24px;
        min-height: 190px;
        transition: transform 0.2s ease;
    }

    .radar-feature:hover {
        transform: translateY(-3px);
        border-color: #60A5FA;
    }

    .radar-feature-icon {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 46px;
        height: 46px;
        background: rgba(37,99,235,0.1);
        border-radius: 12px;
        font-size: 23px;
        margin-bottom: 15px;
    }

    .radar-feature h3 {
        font-size: 18px;
        font-weight: 700;
        margin: 0 0 10px;
        padding: 0;
    }

    .radar-feature p {
        font-size: 14px;
        line-height: 1.65;
        opacity: 0.8;
        margin: 0;
    }

    /* Technology badges */

    .radar-tech {
        display: flex;
        justify-content: center;
        flex-wrap: wrap;
        gap: 10px;
        margin: 20px 0 35px;
    }

    .radar-tech span {
        border: 1px solid rgba(127,145,170,0.3);
        border-radius: 8px;
        padding: 9px 16px;
        font-size: 13px;
        font-weight: 600;
    }

    /* Portfolio footer */

    .radar-footer {
        text-align: center;
        padding: 25px 10px;
        opacity: 0.75;
        font-size: 13px;
        line-height: 1.8;
    }

    /* Responsive layout */

    @media (max-width: 900px) {

        .radar-feature-grid {
            grid-template-columns: repeat(2, 1fr);
        }

        .radar-hero {
            padding: 32px 26px;
        }
    }

    @media (max-width: 550px) {

        .radar-feature-grid {
            grid-template-columns: 1fr;
        }

        .radar-stats {
            grid-template-columns: 1fr;
        }

        .radar-hero {
            padding: 28px 20px;
        }

        .radar-hero h1 {
            font-size: 32px;
        }
    }

    </style>
    """)


def render_hero():

    st.html("""
    <div class="radar-hero">

        <div class="radar-brand">
            🧭 AI Job Radar
        </div>

        <div class="radar-eyebrow">
            INTELLIGENT CAREER DISCOVERY
        </div>

        <h1>
            Find opportunities that match
            your potential.
        </h1>

        <p>
            An intelligent career platform combining
            machine learning, semantic search, and
            generative AI to help you discover
            relevant opportunities and build stronger
            job applications.
        </p>

        <div class="radar-version">
            VERSION 3.0 · PORTFOLIO BETA
        </div>

    </div>
    """)


def render_capabilities():

    st.html("""
    <div class="radar-stats">

        <div class="radar-stat">
            <div class="radar-stat-value">384D</div>
            <div class="radar-stat-label">
                Semantic Embeddings
            </div>
        </div>

        <div class="radar-stat">
            <div class="radar-stat-value">3</div>
            <div class="radar-stat-label">
                Matching Methods
            </div>
        </div>

        <div class="radar-stat">
            <div class="radar-stat-value">100</div>
            <div class="radar-stat-label">
                Max Jobs per Search
            </div>
        </div>

    </div>
    """)


def render_features():

    st.html("""
    <div class="radar-section">
        <h2>A smarter approach to your career</h2>
        <p>
            One platform. Multiple intelligent capabilities.
        </p>
    </div>

    <div class="radar-feature-grid">

        <div class="radar-feature">

            <div class="radar-feature-icon">🧠</div>

            <h3>Intelligent Job Matching</h3>

            <p>
                Hybrid NLP ranking combining semantic
                embeddings, skill matching and TF-IDF
                cosine similarity.
            </p>

        </div>

        <div class="radar-feature">

            <div class="radar-feature-icon">📄</div>

            <h3>AI Resume Studio</h3>

            <p>
                Generate personalized resumes and
                cover letters tailored to specific
                job opportunities.
            </p>

        </div>

        <div class="radar-feature">

            <div class="radar-feature-icon">📊</div>

            <h3>Career Intelligence</h3>

            <p>
                Explore skill demand, potential skill
                gaps, compensation information and
                resume relevance.
            </p>

        </div>

        <div class="radar-feature">

            <div class="radar-feature-icon">📋</div>

            <h3>Application Tracker</h3>

            <p>
                Organize saved opportunities, application
                statuses, interview dates and
                personal notes.
            </p>

        </div>

        <div class="radar-feature">

            <div class="radar-feature-icon">🔍</div>

            <h3>Advanced Job Discovery</h3>

            <p>
                Search opportunities using location,
                work arrangement, experience level
                and employment preferences.
            </p>

        </div>

        <div class="radar-feature">

            <div class="radar-feature-icon">🔒</div>

            <h3>Privacy-conscious Design</h3>

            <p>
                Session-based resume processing
                and explicit disclosure of
                AI document generation.
            </p>

        </div>

    </div>
    """)


def render_technology():

    st.html("""
    <div class="radar-section">

        <h2>Built with modern AI technology</h2>

        <p>
            An end-to-end machine learning
            and generative AI application.
        </p>

    </div>

    <div class="radar-tech">

        <span>Python</span>
        <span>Sentence Transformers</span>
        <span>MiniLM</span>
        <span>PyTorch</span>
        <span>Scikit-learn</span>
        <span>NumPy</span>
        <span>OpenAI</span>
        <span>SerpAPI</span>
        <span>Supabase</span>
        <span>Streamlit</span>

    </div>
    """)


def render_footer():

    st.divider()

    st.html("""
    <div class="radar-footer">

        <strong>
            AI Job Radar
        </strong>

        <br>

        Designed and Developed by Huta Raj Banjade, Ph.D.

        <br>

        Career Intelligence · NLP · Generative AI

        <br><br>

        Beta version. Match scores represent
        algorithmic relevance, not hiring probability.

    </div>
    """)
