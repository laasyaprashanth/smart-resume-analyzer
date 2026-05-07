"""
Resume parser: extracts raw text from uploaded PDF or DOCX files.
"""

import io
import pdfplumber
import docx


def parse_pdf(file_bytes: bytes) -> str:
    """Extract text from a PDF file given as bytes."""
    text = ""
    try:
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        raise ValueError(f"Failed to parse PDF: {e}")
    return text.strip()


def parse_docx(file_bytes: bytes) -> str:
    """Extract text from a DOCX file given as bytes."""
    text = ""
    try:
        doc = docx.Document(io.BytesIO(file_bytes))
        for para in doc.paragraphs:
            if para.text.strip():
                text += para.text + "\n"
        # Also extract from tables (resumes often use tables for layout)
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    if cell.text.strip():
                        text += cell.text + "\n"
    except Exception as e:
        raise ValueError(f"Failed to parse DOCX: {e}")
    return text.strip()


def parse_resume(file_bytes: bytes, filename: str) -> str:
    """Dispatch parser based on file extension."""
    name = filename.lower()
    if name.endswith(".pdf"):
        return parse_pdf(file_bytes)
    if name.endswith((".docx", ".doc")):
        return parse_docx(file_bytes)
    raise ValueError("Unsupported file format. Please upload a PDF or DOCX file.")
