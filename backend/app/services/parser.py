import io
from pathlib import Path

import fitz
from docx import Document


def extract_text(file_path: str, file_type: str) -> str:
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    ft = file_type.lower().lstrip(".")
    if ft == "pdf":
        return _extract_pdf(path)
    if ft == "docx":
        return _extract_docx(path)
    if ft == "txt":
        return path.read_text(encoding="utf-8", errors="replace")
    raise ValueError(f"Unsupported file type: {file_type}")


def _extract_pdf(path: Path) -> str:
    doc = fitz.open(path)
    parts: list[str] = []
    try:
        for page in doc:
            parts.append(page.get_text())
    finally:
        doc.close()
    return "\n\n".join(parts).strip()


def _extract_docx(path: Path) -> str:
    document = Document(str(path))
    return "\n\n".join(p.text for p in document.paragraphs if p.text.strip()).strip()


def extract_text_from_bytes(data: bytes, file_type: str) -> str:
    ft = file_type.lower().lstrip(".")
    if ft == "pdf":
        doc = fitz.open(stream=data, filetype="pdf")
        try:
            parts = [page.get_text() for page in doc]
        finally:
            doc.close()
        return "\n\n".join(parts).strip()
    if ft == "docx":
        document = Document(io.BytesIO(data))
        return "\n\n".join(p.text for p in document.paragraphs if p.text.strip()).strip()
    if ft == "txt":
        return data.decode("utf-8", errors="replace").strip()
    raise ValueError(f"Unsupported file type: {file_type}")
