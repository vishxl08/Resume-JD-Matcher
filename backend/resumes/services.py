import re
from pathlib import Path

from analysis.nlp import extract_skills


def extract_resume_text(uploaded_file):
    if not uploaded_file:
        return ""

    suffix = Path(uploaded_file.name).suffix.lower()
    if suffix == ".pdf":
        import pdfplumber

        with pdfplumber.open(uploaded_file) as pdf:
            return "\n".join(page.extract_text() or "" for page in pdf.pages).strip()

    if suffix == ".docx":
        from docx import Document

        document = Document(uploaded_file)
        return "\n".join(paragraph.text for paragraph in document.paragraphs).strip()

    return uploaded_file.read().decode("utf-8", errors="ignore")


def parse_resume_text(text):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    first_line = lines[0] if lines else ""
    email = re.search(r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}", text, re.I)
    phone = re.search(r"(?:\+?\d[\s-]?){8,14}\d", text)

    return {
        "parsed_name": first_line[:180] if len(first_line) < 80 else "",
        "email": email.group(0) if email else "",
        "phone": phone.group(0) if phone else "",
        "skills": extract_skills(text),
        "companies": extract_entities(text, ["Inc", "LLC", "Labs", "AI", "Systems"]),
        "job_titles": extract_titles(text),
        "education": extract_education(text),
    }


def extract_entities(text, suffixes):
    pattern = r"\b([A-Z][A-Za-z0-9&.\- ]{2,60}(?:" + "|".join(suffixes) + r"))\b"
    return sorted(set(match.strip() for match in re.findall(pattern, text)))[:12]


def extract_titles(text):
    titles = [
        "software engineer",
        "machine learning engineer",
        "data scientist",
        "backend developer",
        "frontend developer",
        "full stack developer",
        "product manager",
        "devops engineer",
    ]
    lower = text.lower()
    return [title for title in titles if title in lower]


def extract_education(text):
    matches = re.findall(r"\b(?:B\.?Tech|M\.?Tech|BSc|MSc|MBA|PhD|Bachelor|Master)[^\n]{0,100}", text, re.I)
    return [match.strip() for match in matches[:6]]
