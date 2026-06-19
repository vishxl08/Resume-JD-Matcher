from rest_framework import serializers

from analysis.models import Analysis, BulletRewrite, JobDescription, SkillGap


class JobDescriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobDescription
        fields = ["id", "company", "role", "text", "skills", "keywords", "created_at"]


class SkillGapSerializer(serializers.ModelSerializer):
    class Meta:
        model = SkillGap
        fields = ["id", "name", "gap_type", "frequency", "evidence"]


class BulletRewriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = BulletRewrite
        fields = ["id", "original", "rewritten", "explanation", "order"]


class AnalysisSerializer(serializers.ModelSerializer):
    job_description = JobDescriptionSerializer(read_only=True)
    skill_gaps = SkillGapSerializer(many=True, read_only=True)
    bullet_rewrites = BulletRewriteSerializer(many=True, read_only=True)
    resume_title = serializers.CharField(source="resume.title", read_only=True)

    class Meta:
        model = Analysis
        fields = [
            "id",
            "resume",
            "resume_title",
            "job_description",
            "depth",
            "match_score",
            "section_breakdown",
            "keyword_evidence",
            "persona_review",
            "recommendations",
            "groq_used",
            "skill_gaps",
            "bullet_rewrites",
            "created_at",
        ]


class AnalyseRequestSerializer(serializers.Serializer):
    resume_id = serializers.IntegerField(required=False)
    resume_text = serializers.CharField(required=False, allow_blank=True)
    resume_title = serializers.CharField(required=False, allow_blank=True)
    jd_text = serializers.CharField()
    depth = serializers.ChoiceField(choices=["quick", "deep", "expert"], default="deep")
