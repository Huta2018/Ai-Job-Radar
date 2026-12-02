
import io
import re
import zipfile

from pdfminer.high_level import extract_text
from docx import Document


def clean_resume_text(text: str) -> str:
    """
    Normalize extracted resume text.
    """

    text = text.replace("\x00", "")
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def extract_pdf_text(file_bytes: bytes) -> str:
    """
    Extract text from a PDF resume.
    """

    return extract_text(io.BytesIO(file_bytes))


def extract_docx_text(file_bytes: bytes) -> str:
    """
    Extract text from a DOCX resume, including tables.
    """

    document = Document(io.BytesIO(file_bytes))

    sections = []

    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            sections.append(paragraph.text)

    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:
                if cell.text.strip():
                    sections.append(cell.text)

    return "\n".join(sections)


def extract_resume_text(file_bytes: bytes) -> str:
    """
    Automatically detect PDF or DOCX format
    and return cleaned resume text.
    """

    if not file_bytes:
        raise ValueError("The uploaded resume is empty.")

    try:

        if file_bytes.startswith(b"%PDF-"):
            text = extract_pdf_text(file_bytes)

        elif zipfile.is_zipfile(io.BytesIO(file_bytes)):
            text = extract_docx_text(file_bytes)

        else:
            raise ValueError(
                "Unsupported file format. "
                "Please upload a PDF or DOCX resume."
            )

    except Exception as error:
        raise ValueError(
            f"Unable to read the resume: {error}"
        ) from error

    text = clean_resume_text(text)

    if not text:
        raise ValueError(
            "No readable text was found. "
            "If this is a scanned PDF, please upload "
            "a text-based PDF or DOCX file."
        )

    return text
