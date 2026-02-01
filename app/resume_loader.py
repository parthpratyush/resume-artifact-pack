import pdfplumber
from docx import Document


def load_resume(path: str) -> str:
    """
    Load resume from PDF, DOCX, or TXT and return raw text.
    NO parsing. NO AI. NO inference.
    """
    if path.lower().endswith(".pdf"):
        return _load_pdf(path)

    if path.lower().endswith(".docx"):
        return _load_docx(path)

    if path.lower().endswith(".txt"):
        return _load_txt(path)

    raise ValueError("Unsupported file format. Use PDF, DOCX, or TXT.")


def _load_pdf(path: str) -> str:
    text = ""
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text.strip()


def _load_docx(path: str) -> str:
    doc = Document(path)
    lines = [p.text for p in doc.paragraphs if p.text.strip()]
    return "\n".join(lines)


def _load_txt(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read().strip()
