import { useQuery } from "react-query";
import { useParams } from "react-router-dom";

import { api } from "../api/client";
import BulletDiff from "../components/BulletDiff";
import PageHead from "../components/PageHead";
import ScoreRing from "../components/ScoreRing";
import SkillGapPanel from "../components/SkillGapPanel";

export default function Results() {
  const { id } = useParams();
  const query = useQuery(["analysis", id], async () => {
    const { data } = await api.get(`/analyses/${id}/`);
    return data;
  });

  if (query.isLoading) return <p>Loading result...</p>;
  if (query.error) return <p>{query.error.message}</p>;
  const analysis = query.data;

  return (
    <>
      <PageHead eyebrow="Showcase Page" title={`${analysis.match_score}% Match`}>
        {analysis.job_description.role} {analysis.job_description.company ? `at ${analysis.job_description.company}` : ""}
      </PageHead>
      <section className="grid">
        <div className="card" style={{ display: "grid", gridTemplateColumns: "180px 1fr", gap: 20, alignItems: "center" }}>
          <ScoreRing score={analysis.match_score} />
          <div>
            <h3>Section Breakdown</h3>
            {Object.entries(analysis.section_breakdown).map(([key, value]) => (
              <p key={key}><strong>{key}</strong>: {value}%</p>
            ))}
            <p className="muted">Groq used: {analysis.groq_used ? "yes" : "fallback"}</p>
          </div>
        </div>
        <SkillGapPanel gaps={analysis.skill_gaps} />
        <div className="card">
          <h3>Hiring Manager Persona Review</h3>
          <p><strong>{analysis.persona_review.verdict}</strong></p>
          <p>{analysis.persona_review.summary}</p>
          {(analysis.persona_review.section_notes || []).map((note) => <p className="muted" key={note}>{note}</p>)}
        </div>
        <BulletDiff rewrites={analysis.bullet_rewrites} />
        <div className="card">
          <h3>Exports</h3>
          <br />
          <a className="button" href={`/api/analyses/${analysis.id}/export/pdf/`}>PDF</a>{" "}
          <a className="button secondary" href={`/api/analyses/${analysis.id}/export/docx/`}>DOCX</a>
        </div>
      </section>
    </>
  );
}
