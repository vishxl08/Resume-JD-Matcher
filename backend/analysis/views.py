from django.http import FileResponse
from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from analysis.exports import analysis_to_docx, analysis_to_pdf
from analysis.models import Analysis
from analysis.serializers import AnalyseRequestSerializer, AnalysisSerializer
from analysis.services import run_analysis
from resumes.models import Resume
from resumes.services import parse_resume_text


class AnalysisViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = AnalysisSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return (
            Analysis.objects.filter(user=self.request.user)
            .select_related("resume", "job_description")
            .prefetch_related("skill_gaps", "bullet_rewrites")
        )

    @action(detail=False, methods=["post"], url_path="run")
    def run(self, request):
        serializer = AnalyseRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        resume = None
        if data.get("resume_id"):
            resume = Resume.objects.filter(id=data["resume_id"], user=request.user).first()
        if not resume:
            resume_text = data.get("resume_text", "")
            parsed = parse_resume_text(resume_text)
            resume = Resume.objects.create(
                user=request.user,
                title=data.get("resume_title") or "Pasted Resume",
                raw_text=resume_text,
                **parsed,
            )

        analysis = run_analysis(
            user=request.user,
            resume=resume,
            jd_text=data["jd_text"],
            depth=data["depth"],
        )
        return Response(AnalysisSerializer(analysis).data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=["get"], url_path="history")
    def history(self, request):
        return Response(AnalysisSerializer(self.get_queryset(), many=True).data)

    @action(detail=True, methods=["get"], url_path="status")
    def status(self, request, pk=None):
        return Response({"status": "completed", "result_id": self.get_object().id})

    @action(detail=True, methods=["get"], url_path="export/pdf")
    def export_pdf(self, request, pk=None):
        analysis = self.get_object()
        return FileResponse(analysis_to_pdf(analysis), as_attachment=True, filename=f"analysis-{analysis.id}.pdf")

    @action(detail=True, methods=["get"], url_path="export/docx")
    def export_docx(self, request, pk=None):
        analysis = self.get_object()
        return FileResponse(analysis_to_docx(analysis), as_attachment=True, filename=f"analysis-{analysis.id}.docx")
