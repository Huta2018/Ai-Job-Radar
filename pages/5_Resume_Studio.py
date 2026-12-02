import streamlit as st
import hashlib
import json

from core.navigation import render_sidebar
from core.resume import extract_resume_text
from core.tracker import get_applications

from core.resume_studio import (
    DOCUMENT_TYPES,
    generate_document,
    create_word_document,
    make_filename
)


# ---------------------------------
# Page configuration
# ---------------------------------

st.set_page_config(
    page_title="Resume Studio | AI Job Radar",
    page_icon="📄",
    layout="wide"
)

render_sidebar()


# ---------------------------------
# Branded page header
# ---------------------------------

st.markdown("""
<style>
.studio-header {
    background: #102b50;
    color: white;
    padding: 1.5rem 2rem;
    border-radius: 16px;
    margin-bottom: 1.5rem;
}

.studio-header h1 {
    color: white;
    margin: 0;
}

.studio-header p {
    color: #e0eaf8;
    margin-bottom: 0;
}
</style>

<div class="studio-header">
    <h1>📄 AI Resume Studio</h1>
    <p>
        Create personalized application documents
        for your next career opportunity.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------------------------
# Session document storage
# ---------------------------------

if "studio_documents" not in st.session_state:

    st.session_state.studio_documents = {}

documents = st.session_state.studio_documents


# ---------------------------------
# Load candidate resume
# ---------------------------------

st.subheader("1. Your Resume")

resume_bytes = st.session_state.get(
    "resume_bytes"
)

if resume_bytes:

    st.success(
        "Your previously uploaded resume is available."
    )

uploaded_resume = st.file_uploader(
    "Upload a new resume or use your current resume",
    type=["pdf", "docx"],
    key="studio_resume_upload"
)

if uploaded_resume is not None:

    resume_bytes = uploaded_resume.getvalue()

if not resume_bytes:

    st.warning(
        "Please upload your resume to continue."
    )

    st.stop()

try:

    resume_text = extract_resume_text(
        resume_bytes
    )

except ValueError as error:

    st.error(str(error))

    st.stop()


# ---------------------------------
# Choose target job
# ---------------------------------

st.divider()

st.subheader("2. Select Your Target Job")

applications = get_applications()

sources = ["Enter Job Manually"]

if applications:

    sources.insert(
        0, "Saved Opportunities"
    )

source = st.radio(
    "Job description source",
    sources,
    horizontal=True
)

if source == "Saved Opportunities":

    job_ids = list(applications.keys())

    selected_id = st.selectbox(
        "Choose an opportunity",
        job_ids,
        format_func=lambda job_id: (
            applications[job_id]["title"]
            + " — "
            + applications[job_id]["company"]
        )
    )

    job = applications[selected_id].copy()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Saved AI Match",
        f"{job.get('match_score', 0):.1f}%"
    )

    col2.metric(
        "Application Status",
        job.get("status", "Saved")
    )

    col3.metric(
        "Work Arrangement",
        job.get("work_arrangement", "Unknown")
    )

    with st.expander("View Job Description"):

        st.text(
            job.get("description", "")
        )

else:

    col1, col2 = st.columns(2)

    with col1:

        title = st.text_input(
            "Target job title"
        )

    with col2:

        company = st.text_input(
            "Company name"
        )

    description = st.text_area(
        "Paste the complete job description",
        height=220
    )

    job = {
        "title": title,
        "company": company,
        "description": description
    }


# ---------------------------------
# Validate target job
# ---------------------------------

if not str(job.get("title") or "").strip():

    st.info(
        "Enter a target job title to continue."
    )

    st.stop()

if not str(job.get("description") or "").strip():

    st.warning(
        "A complete job description is required "
        "for meaningful resume tailoring."
    )

    st.stop()


# ---------------------------------
# Document customization
# ---------------------------------

st.divider()

st.subheader("3. Customize Your Documents")

style = st.selectbox(
    "Writing style",
    [
        "Professional",
        "Concise",
        "Technical",
        "Executive"
    ]
)

additional_instructions = st.text_area(
    "Additional preferences (optional)",
    placeholder=(
        "For example: emphasize scientific "
        "machine learning experience and "
        "relevant research projects."
    ),
    max_chars=1500
)

st.caption(
    "Generation sends your resume, job description, "
    "and writing preferences to OpenAI. "
    "Each generation request may incur API charges."
)

consent = st.checkbox(
    "I agree to send this information to OpenAI "
    "to generate my application documents."
)


# ---------------------------------
# Identify document workspace
# ---------------------------------

payload = json.dumps(
    {
        "resume": hashlib.sha256(
            resume_bytes
        ).hexdigest(),

        "title": job.get("title"),

        "company": job.get("company"),

        "location": job.get("location"),

        "description": job.get("description"),

        "style": style,

        "instructions": additional_instructions
    },
    sort_keys=True,
    ensure_ascii=False
)

workspace_id = hashlib.sha256(
    payload.encode("utf-8")
).hexdigest()[:24]


# ---------------------------------
# Generate application documents
# ---------------------------------

st.divider()

st.subheader("4. Generate Application Documents")

document_type = st.radio(
    "Document type",
    DOCUMENT_TYPES,
    horizontal=True
)

document_key = (
    f"{workspace_id}_{document_type}"
)

editor_key = (
    f"editor_{document_key}"
)


# ---------------------------------
# Generation error handling
# ---------------------------------

def show_generation_error(error):

    status = getattr(
        error, "status_code", None
    )

    code = getattr(
        error, "code", None
    )

    if status == 401:

        st.error(
            "OpenAI authentication failed. "
            "Check your configured API key."
        )

    elif status == 403:

        st.error(
            "Your OpenAI API key does not have "
            "permission for this operation."
        )

    elif status == 429:

        if code == "insufficient_quota":

            st.error(
                "OpenAI API quota is insufficient. "
                "Check your API billing account."
            )

        else:

            st.error(
                "OpenAI request limit reached. "
                "Please try again later."
            )

    elif status == 404:

        st.error(
            "The configured AI model is unavailable."
        )

    elif isinstance(error, ValueError):

        st.error(
            "Check your OpenAI configuration."
        )

    else:

        st.error(
            "Document generation failed. "
            "Please try again."
        )


# ---------------------------------
# Generate button
# ---------------------------------

if st.button(
    f"Generate {document_type}",
    type="primary",
    disabled=not consent,
    use_container_width=True
):

    try:

        with st.spinner(
            f"Generating {document_type.lower()}..."
        ):

            output = generate_document(
                resume_text=resume_text,
                job=job,
                document_type=document_type,
                style=style,
                additional_instructions=(
                    additional_instructions
                )
            )

        documents[document_key] = {

            "content": output,

            "document_type": document_type,

            "title": job.get("title", ""),

            "company": job.get("company", "")
        }

        # Reset the editor only after successful generation.
        st.session_state[editor_key] = output

        st.success(
            f"{document_type} generated successfully."
        )

    except Exception as error:

        show_generation_error(error)


# ---------------------------------
# Editable document workspace
# ---------------------------------

if document_key in documents:

    st.divider()

    st.subheader(f"5. Review Your {document_type}")

    st.warning(
        "Review all AI-generated content before "
        "submitting it to an employer. "
        "Verify facts, dates and qualifications."
    )

    if editor_key not in st.session_state:

        st.session_state[editor_key] = (
            documents[document_key]["content"]
        )

    edited_content = st.text_area(
        "Edit your document",
        key=editor_key,
        height=550
    )

    documents[document_key]["content"] = (
        edited_content
    )

    with st.expander(
        "Formatted Document Preview"
    ):

        st.markdown(edited_content)

    filename = make_filename(
        job,
        document_type
    )

    col1, col2 = st.columns(2)

    with col1:

        st.download_button(
            "Download Word Document",
            data=create_word_document(
                edited_content,
                document_type
            ),
            file_name=f"{filename}.docx",
            mime=(
                "application/vnd.openxmlformats-"
                "officedocument.wordprocessingml.document"
            ),
            use_container_width=True
        )

    with col2:

        st.download_button(
            "Download Text Document",
            data=edited_content.encode("utf-8"),
            file_name=f"{filename}.txt",
            mime="text/plain",
            use_container_width=True
        )


# ---------------------------------
# Document history
# ---------------------------------

st.divider()

with st.expander("Session Document History"):

    st.caption(
        f"{len(documents)} generated documents"
    )

    if not documents:

        st.info(
            "Generated documents will appear here."
        )

    for key, record in documents.items():

        st.write(
            f"**{record['document_type']}** — "
            f"{record['title']} at "
            f"{record['company']}"
        )

        history_filename = make_filename(
            {
                "title": record["title"],
                "company": record["company"]
            },
            record["document_type"]
        )

        st.download_button(
            "Download Word",
            data=create_word_document(
                record["content"],
                record["document_type"]
            ),
            file_name=f"{history_filename}.docx",
            mime=(
                "application/vnd.openxmlformats-"
                "officedocument.wordprocessingml.document"
            ),
            key=f"history_{key}"
        )

    if documents:

        confirm_clear = st.checkbox(
            "Confirm clearing generated documents"
        )

        if st.button(
            "Clear Document History",
            disabled=not confirm_clear
        ):

            documents.clear()

            for key in list(st.session_state.keys()):

                if key.startswith("editor_"):

                    del st.session_state[key]

            st.rerun()


st.caption(
    "Documents are stored in the current session. "
    "Download them before closing or refreshing "
    "your browser session."
)
