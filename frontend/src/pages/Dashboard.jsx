import { Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { useQuery } from "react-query";

import { api } from "../api/client";
import PageHead from "../components/PageHead";

export default function Dashboard() {
  const stats = useQuery("stats", async () => {
    const { data } = await api.get("/dashboard/stats/");
    return data;
  });
  const timeline = useQuery("timeline", async () => {
    const { data } = await api.get("/dashboard/improvement/");
    return data;
  });

  return (
    <>
      <PageHead eyebrow="Dashboard" title="Improvement Tracker">
        See score evolution and common missing skills across JDs.
      </PageHead>
      <section className="grid three">
        <Stat label="Total Analyses" value={stats.data?.total_analyses || 0} />
        <Stat label="Best Score" value={stats.data?.best_score || 0} />
        <Stat label="Average Score" value={stats.data?.average_score || 0} />
      </section>
      <br />
      <section className="grid two">
        <div className="card">
          <h3>Score Timeline</h3>
          <div style={{ height: 260 }}>
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={timeline.data || []}>
                <XAxis dataKey="date" />
                <YAxis domain={[0, 100]} />
                <Tooltip />
                <Line dataKey="score" stroke="#2563eb" strokeWidth={3} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>
        <div className="card">
          <h3>Top Missing Skills</h3>
          <br />
          <div className="pill-row">
            {(stats.data?.top_missing_skills || []).map((skill) => (
              <span className="pill amber" key={skill.name}>{skill.name} · {skill.count}</span>
            ))}
          </div>
        </div>
      </section>
    </>
  );
}

function Stat({ label, value }) {
  return (
    <div className="card stat">
      <b>{value}</b>
      <span className="muted">{label}</span>
    </div>
  );
}
