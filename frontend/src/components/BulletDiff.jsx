import ReactDiffViewer from "react-diff-viewer-continued";

export default function BulletDiff({ rewrites = [] }) {
  return (
    <div className="card">
      <h3>Bullet Rewrites</h3>
      <br />
      <div className="grid">
        {rewrites.map((rewrite) => (
          <div key={rewrite.id} className="card" style={{ boxShadow: "none" }}>
            <ReactDiffViewer
              oldValue={rewrite.original}
              newValue={rewrite.rewritten}
              splitView
              hideLineNumbers
            />
            <p className="muted">{rewrite.explanation}</p>
          </div>
        ))}
      </div>
    </div>
  );
}
