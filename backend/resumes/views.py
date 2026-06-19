from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from resumes.models import Resume
from resumes.serializers import ResumeSerializer
from resumes.services import extract_resume_text, parse_resume_text


class ResumeViewSet(viewsets.ModelViewSet):
    serializer_class = ResumeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Resume.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        raw_text = serializer.validated_data.get("raw_text", "")
        uploaded_file = serializer.validated_data.get("file")
        if uploaded_file and not raw_text:
            raw_text = extract_resume_text(uploaded_file)
        parsed = parse_resume_text(raw_text)
        serializer.save(user=self.request.user, raw_text=raw_text, **parsed)

    @action(detail=False, methods=["post"], url_path="upload")
    def upload(self, request):
        title = request.data.get("title") or request.data.get("name") or "Untitled Resume"
        uploaded_file = request.FILES.get("file")
        raw_text = request.data.get("raw_text") or request.data.get("text") or ""
        if uploaded_file and not raw_text:
            raw_text = extract_resume_text(uploaded_file)
        if len(raw_text.strip()) < 40:
            return Response({"detail": "Upload a PDF/DOCX/TXT or paste resume text."}, status=status.HTTP_400_BAD_REQUEST)
        parsed = parse_resume_text(raw_text)
        resume = Resume.objects.create(user=request.user, title=title, file=uploaded_file, raw_text=raw_text, **parsed)
        return Response(ResumeSerializer(resume).data, status=status.HTTP_201_CREATED)
