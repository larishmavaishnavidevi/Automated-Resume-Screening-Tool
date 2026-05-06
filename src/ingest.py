import re
from pathlib import Path
from docx import Document
from pdfminer.high_level import extract_text

def read_text(path: str) -> str:
    """Extracts clean text from PDF, DOCX, or text files."""
    p = Path(path)
    if p.suffix.lower() == ".pdf":
        txt = extract_text(path)
    elif p.suffix.lower() == ".docx":
        doc = Document(path)
        txt = "\n".join([p.text for p in doc.paragraphs])
    else:
        txt = Path(path).read_text(encoding="utf-8")
    return re.sub(r'\s+', ' ', txt).strip()