import math
import re
from collections import Counter

SKILL_BANK = [
    "python", "javascript", "typescript", "react", "node", "django", "flask", "fastapi",
    "sql", "postgresql", "mysql", "mongodb", "redis", "aws", "azure", "gcp", "docker",
    "kubernetes", "ci/cd", "git", "linux", "machine learning", "nlp", "llm", "langchain",
    "pytorch", "tensorflow", "pandas", "numpy", "spark", "airflow", "celery", "rest api",
    "graphql", "microservices", "system design", "data engineering", "etl", "security",
    "testing", "pytest", "jest", "tailwind", "redux", "zustand", "recharts", "cross-encoder",
    "sentence-transformers", "spacy", "pdfplumber", "python-docx", "weasyprint", "reportlab",
]

STOPWORDS = set(
    "and the for with from that this you your our are will have has into using use can able across about "
    "role team teams work build building experience years plus need needs required preferred".split()
)


def normalize(text):
    return re.sub(r"\s+", " ", str(text).lower()).strip()


def extract_skills(text):
    lower = normalize(text)
    skills = [skill for skill in SKILL_BANK if skill in lower]
    return sorted(skills, key=lambda item: (-frequency(item, lower), item))


def important_keywords(text, limit=80):
    words = re.findall(r"[a-z][a-z0-9+#./-]{2,}", normalize(text))
    counts = Counter(word for word in words if word not in STOPWORDS)
    return [word for word, _ in counts.most_common(limit)]


def frequency(term, text):
    return len(re.findall(re.escape(term), normalize(text)))


def extract_bullets(text, limit=8):
    bullets = [
        re.sub(r"^[-*•]\s*|^\d+\.\s*", "", line.strip())
        for line in text.splitlines()
        if re.match(r"^\s*([-*•]|\d+\.)", line)
    ]
    if bullets:
        return bullets[:limit]
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+", text) if len(part.strip()) > 50][:limit]


def semantic_similarity(resume_text, jd_text):
    try:
        from sentence_transformers import SentenceTransformer, util

        model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
        embeddings = model.encode([resume_text[:4000], jd_text[:4000]], convert_to_tensor=True)
        return float(util.cos_sim(embeddings[0], embeddings[1]).item())
    except Exception:
        return token_similarity(resume_text, jd_text)


def cross_encoder_score(pairs):
    try:
        from sentence_transformers import CrossEncoder

        model = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")
        scores = model.predict(pairs)
        return [float(score) for score in scores]
    except Exception:
        return [token_similarity(left, right) for left, right in pairs]


def token_similarity(left, right):
    left_tokens = set(important_keywords(left, 120))
    right_tokens = set(important_keywords(right, 120))
    if not left_tokens or not right_tokens:
        return 0.0
    return len(left_tokens & right_tokens) / math.sqrt(len(left_tokens) * len(right_tokens))


def section_between(text, starts, ends):
    lower = text.lower()
    start_indexes = [lower.find(start) for start in starts if lower.find(start) >= 0]
    if not start_indexes:
        return ""
    start = min(start_indexes)
    after = lower[start + 1 :]
    end_candidates = [after.find(end) for end in ends if after.find(end) > 20]
    end = start + 1 + min(end_candidates) if end_candidates else len(text)
    return text[start:end]


def infer_role(text):
    match = re.search(r"(?:position|role|title)\s*[:\-]\s*([^\n.]+)", text, re.I)
    if match:
        return match.group(1).strip()[:180]
    match = re.search(r"(?:hiring|seeking|looking for)\s+(?:a|an)?\s*([A-Za-z ]{4,60})", text, re.I)
    return match.group(1).strip() if match else "Target Role"


def infer_company(text):
    match = re.search(r"(?:company|at)\s*[:\-]\s*([^\n.]+)", text, re.I)
    return match.group(1).strip()[:180] if match else ""
