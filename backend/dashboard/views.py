from rest_framework import permissions
from rest_framework.response import Response
from rest_framework.views import APIView

from analysis.models import Analysis, SkillGap


class DashboardStatsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        analyses = Analysis.objects.filter(user=request.user)
        scores = list(analyses.values_list("match_score", flat=True))
        gaps = (
            SkillGap.objects.filter(analysis__user=request.user)
            .exclude(gap_type="have")
            .values_list("name", flat=True)
        )
        counts = {}
        for gap in gaps:
            counts[gap] = counts.get(gap, 0) + 1
        return Response(
            {
                "total_analyses": analyses.count(),
                "best_score": max(scores) if scores else 0,
                "average_score": round(sum(scores) / len(scores)) if scores else 0,
                "top_missing_skills": [
                    {"name": name, "count": count}
                    for name, count in sorted(counts.items(), key=lambda item: item[1], reverse=True)[:10]
                ],
            }
        )


class ImprovementView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        analyses = Analysis.objects.filter(user=request.user).select_related("job_description").order_by("created_at")
        return Response(
            [
                {
                    "id": analysis.id,
                    "date": analysis.created_at.date().isoformat(),
                    "score": analysis.match_score,
                    "role": analysis.job_description.role,
                    "company": analysis.job_description.company,
                }
                for analysis in analyses
            ]
        )
