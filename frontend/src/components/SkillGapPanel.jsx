export default function SkillGapPanel({ gaps = [] }) {
  const groups = {
    have: gaps.filter((gap) => gap.gap_type === "have"),
    learnable: gaps.filter((gap) => gap.gap_type === "learnable"),
    deeply_missing: gaps.filter((gap) => gap.gap_type === "deeply_missing")
  };

  return (
    <div className="grid three">
      <GapColumn title="Have" tone="green" items={groups.have} />
      <GapColumn title="Missing but Learnable" tone="amber" items={groups.learnable} />
      <GapColumn title="Deeply Missing" tone="red" items={groups.deeply_missing} />
    </div>
  );
}

function GapColumn({ title, tone, items }) {
  return (
    <div className="card">
      <h3>{title}</h3>
      <br />
      <div className="pill-row">
        {items.length ? items.map((item) => (
          <span className={`pill ${tone}`} key={item.id || item.name}>{item.name} · {item.frequency}</span>
        )) : <span className="muted">No skills here yet.</span>}
      </div>
    </div>
  );
}
