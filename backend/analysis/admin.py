from django.contrib import admin

from analysis.models import Analysis, BulletRewrite, JobDescription, SkillGap


class SkillGapInline(admin.TabularInline):
    model = SkillGap
    extra = 0


class BulletRewriteInline(admin.TabularInline):
    model = BulletRewrite
    extra = 0


@admin.register(Analysis)
class AnalysisAdmin(admin.ModelAdmin):
    list_display = ["resume", "job_description", "match_score", "groq_used", "created_at"]
    inlines = [SkillGapInline, BulletRewriteInline]


admin.site.register(JobDescription)
