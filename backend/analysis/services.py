from django.conf import settings

from analysis.models import Analysis, BulletRewrite, JobDescription, SkillGap
from analysis.nlp import (
    cross_encoder_score,
    extract_bullets,
    extract_skills,
    frequency,
    important_keywords,
    infer_company,
    infer_role,
    section_between,
    semantic_similarity,
    token_similarity,
)


def run_analysis(*, user, resume, jd_text, depth="deep"):
    jd_skills = extract_skills(jd_text)
    jd_keywords = important_keywords(jd_text)
    role = infer_role(jd_text)
    company = infer_company(jd_text)

    jd = JobDescription.objects.create(
        user=user,
        role=role,
        company=company,
        text=jd_text,
        skills=jd_skills,
        keywords=jd_keywords,
    )

    resume_skills = set(resume.skills or [])
    have = [skill for skill in jd_skills if skill in resume_skills]
    missing = [skill for skill in jd_skills if skill not in resume_skills]
    midpoint = (len(missing) + 1) // 2

    experience_text = section_between(resume.raw_text, ["experience", "work history", "employment"], ["education", "projects", "skills"])
    education_text = section_between(resume.raw_text, ["education"], ["skills", "experience", "projects"]) or resume.raw_text

    bi_score = semantic_similarity(resume.raw_text, jd_text) * 100
    cross_scores = cross_encoder_score([(experience_text or resume.raw_text, jd_text), (education_text, jd_text)])
    experience_score = max(0, min(100, cross_scores[0] * 100))
    education_score = max(0, min(100, cross_scores[1] * 100))
    skills_score = (len(have) / max(len(jd_skills), 1)) * 100
    keyword_score = token_similarity(resume.raw_text, jd_text) * 100

    match_score = round(
        skills_score * 0.4
        + experience_score * 0.25
        + bi_score * 0.1
        + education_score * 0.15
        + keyword_score * 0.1
    )

    local_bullets = build_local_rewrites(resume.raw_text, jd_skills, jd_keywords, depth)
    llm_payload = groq_enhancements(
        role=role,
        company=company,
        resume_text=resume.raw_text,
        jd_text=jd_text,
        local_rewrites=local_bullets,
    )

    analysis = Analysis.objects.create(
        user=user,
        resume=resume,
        job_description=jd,
        depth=depth,
        match_score=max(0, min(100, match_score)),
        section_breakdown={
            "skills": round(skills_score),
            "experience": round(experience_score),
            "education": round(education_score),
            "keywords": round(keyword_score),
            "semantic": round(bi_score),
        },
        keyword_evidence={
            "matched": [word for word in jd_keywords if word in important_keywords(resume.raw_text, 120)][:30],
            "missing": [word for word in jd_keywords if word not in important_keywords(resume.raw_text, 120)][:30],
        },
        persona_review=llm_payload.get("persona_review") if llm_payload else local_persona(match_score, role, company, have, missing),
        recommendations=llm_payload.get("recommendations") if llm_payload else local_recommendations(missing),
        groq_used=bool(llm_payload),
    )

    for skill in have:
        SkillGap.objects.create(analysis=analysis, name=skill, gap_type="have", frequency=frequency(skill, jd_text))
    for skill in missing[:midpoint]:
        SkillGap.objects.create(analysis=analysis, name=skill, gap_type="learnable", frequency=frequency(skill, jd_text))
    for skill in missing[midpoint:]:
        SkillGap.objects.create(analysis=analysis, name=skill, gap_type="deeply_missing", frequency=frequency(skill, jd_text))

    rewrites = llm_payload.get("bullet_rewrites") if llm_payload else local_bullets
    for index, rewrite in enumerate(rewrites or []):
        BulletRewrite.objects.create(
            analysis=analysis,
            order=index,
            original=rewrite.get("original", ""),
            rewritten=rewrite.get("rewritten", ""),
            explanation=rewrite.get("explanation", ""),
        )

    return analysis


def build_local_rewrites(resume_text, jd_skills, jd_keywords, depth):
    limit = {"quick": 3, "deep": 6, "expert": 8}.get(depth, 6)
    focus = ", ".join(jd_skills[:3] or jd_keywords[:3])
    rewrites = []
    for bullet in extract_bullets(resume_text, limit):
        rewrites.append(
            {
                "original": bullet,
                "rewritten": f"{bullet.rstrip('.')}, with clearer emphasis on {focus} for this role.",
                "explanation": "Rephrased to mirror truthful JD language without inventing new facts.",
            }
        )
    return rewrites


def groq_enhancements(*, role, company, resume_text, jd_text, local_rewrites):
    if not settings.GROQ_API_KEY:
        return None
    try:
        import json
        import re

        from langchain_groq import ChatGroq

        llm = ChatGroq(model=settings.GROQ_MODEL, api_key=settings.GROQ_API_KEY, temperature=0.2)
        prompt = f"""
Return only valid JSON with keys bullet_rewrites, persona_review, recommendations.
Do not invent facts. Only rewrite existing resume claims.
Role: {role}
Company: {company}
Resume:
{resume_text[:7000]}
Job description:
{jd_text[:7000]}
Local rewrite candidates:
{json.dumps(local_rewrites)}
"""
        response = llm.invoke(prompt)
        content = response.content.strip()
        content = re.sub(r"^```json|```$", "", content).strip()
        return json.loads(content)
    except Exception:
        return None


def local_persona(score, role, company, have, missing):
    return {
        "reviewer": f"Senior reviewer for {role} at {company or 'target company'}",
        "verdict": "Strong callback signal" if score >= 75 else "Needs targeted alignment" if score >= 55 else "Not ready yet",
        "interview_likelihood": "High" if score >= 75 else "Medium" if score >= 55 else "Low",
        "summary": f"Matched {len(have)} required skills. Biggest risk areas: {', '.join(missing[:5]) or 'none obvious'}.",
        "section_notes": [
            "Skills: make the strongest JD-matched skills visible near the top.",
            "Experience: lead bullets with measurable impact and role language.",
            "Education: keep it concise unless the JD values coursework or research.",
        ],
    }


def local_recommendations(missing):
    return [
        f"Add truthful evidence for: {', '.join(missing[:6]) or 'the highest-frequency JD requirements'}.",
        "Move the most relevant project into the top half of the resume.",
        "Quantify scale, latency, cost, revenue, accuracy, adoption, or reliability impact.",
    ]
