from django.conf import settings
from django.db import models


class JobDescription(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="job_descriptions")
    company = models.CharField(max_length=180, blank=True)
    role = models.CharField(max_length=180, blank=True)
    text = models.TextField()
    skills = models.JSONField(default=list, blank=True)
    keywords = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.role or 'Role'} at {self.company or 'Company'}"


class Analysis(models.Model):
    DEPTH_CHOICES = [("quick", "Quick"), ("deep", "Deep"), ("expert", "Expert")]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="analyses")
    resume = models.ForeignKey("resumes.Resume", on_delete=models.CASCADE, related_name="analyses")
    job_description = models.ForeignKey(JobDescription, on_delete=models.CASCADE, related_name="analyses")
    depth = models.CharField(max_length=20, choices=DEPTH_CHOICES, default="deep")
    match_score = models.PositiveSmallIntegerField(default=0)
    section_breakdown = models.JSONField(default=dict, blank=True)
    keyword_evidence = models.JSONField(default=dict, blank=True)
    persona_review = models.JSONField(default=dict, blank=True)
    recommendations = models.JSONField(default=list, blank=True)
    groq_used = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.resume.title} - {self.match_score}%"


class SkillGap(models.Model):
    GAP_TYPES = [("have", "Have"), ("learnable", "Learnable"), ("deeply_missing", "Deeply Missing")]

    analysis = models.ForeignKey(Analysis, on_delete=models.CASCADE, related_name="skill_gaps")
    name = models.CharField(max_length=120)
    gap_type = models.CharField(max_length=30, choices=GAP_TYPES)
    frequency = models.PositiveSmallIntegerField(default=1)
    evidence = models.TextField(blank=True)

    class Meta:
        ordering = ["gap_type", "-frequency", "name"]


class BulletRewrite(models.Model):
    analysis = models.ForeignKey(Analysis, on_delete=models.CASCADE, related_name="bullet_rewrites")
    original = models.TextField()
    rewritten = models.TextField()
    explanation = models.TextField()
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
