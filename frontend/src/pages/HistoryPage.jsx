import { Link } from "react-router-dom";
import { useQuery } from "react-query";

import { api } from "../api/client";
import PageHead from "../components/PageHead";

export default function HistoryPage() {
  const query = useQuery("analyses", async () => {
    const { data } = await api.get("/analyses/history/");
    return data;
  });

  return (
    <>
      <PageHead eyebrow="History" title="Past Analyses">
        Filter-ready history of every JD match run.
      </PageHead>
      <div className="card grid">
        {(query.data || []).map((analysis) => (
          <div className="card" key={analysis.id} style={{ boxShadow: "none", display: "flex", justifyContent: "space-between", gap: 16 }}>
            <div>
              <strong>{analysis.match_score}% · {analysis.job_description.role}</strong>
              <p className="muted">{analysis.resume_title} · {new Date(analysis.created_at).toLocaleString()}</p>
            </div>
            <Link className="button secondary" to={`/analyse/${analysis.id}`}>Open</Link>
          </div>
        ))}
      </div>
    </>
  );
}
