from django.contrib import admin

from resumes.models import Resume


@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ["title", "user", "email", "created_at"]
    search_fields = ["title", "raw_text", "email"]
