from celery import shared_task

from analysis.services import run_analysis
from resumes.models import Resume


@shared_task
def run_analysis_task(user_id, resume_id, jd_text, depth="deep"):
    resume = Resume.objects.get(id=resume_id, user_id=user_id)
    analysis = run_analysis(user=resume.user, resume=resume, jd_text=jd_text, depth=depth)
    return analysis.id
