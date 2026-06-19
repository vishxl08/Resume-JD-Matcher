import { useQuery } from "react-query";

import { api } from "../api/client";
import PageHead from "../components/PageHead";

export default function Resumes() {
  const query = useQuery("resumes", async () => {
    const { data } = await api.get("/resumes/");
    return data;
  });

  return (
    <>
      <PageHead eyebrow="Library" title="Resume Library">
        Uploaded resumes with parsed skills and metadata.
      </PageHead>
      <div className="card grid">
        {(query.data || []).map((resume) => (
          <div className="card" key={resume.id} style={{ boxShadow: "none" }}>
            <h3>{resume.title}</h3>
            <p className="muted">{resume.email || "No email parsed"} · {new Date(resume.created_at).toLocaleString()}</p>
            <div className="pill-row">
              {(resume.skills || []).slice(0, 18).map((skill) => <span className="pill" key={skill}>{skill}</span>)}
            </div>
          </div>
        ))}
      </div>
    </>
  );
}
