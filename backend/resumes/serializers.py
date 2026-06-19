from rest_framework import serializers

from resumes.models import Resume


class ResumeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resume
        fields = [
            "id",
            "title",
            "file",
            "raw_text",
            "parsed_name",
            "email",
            "phone",
            "skills",
            "companies",
            "job_titles",
            "education",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "parsed_name",
            "email",
            "phone",
            "skills",
            "companies",
            "job_titles",
            "education",
            "created_at",
            "updated_at",
        ]
