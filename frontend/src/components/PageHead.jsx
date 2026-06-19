export default function PageHead({ eyebrow, title, children, action }) {
  return (
    <div className="page-head">
      <div>
        <p className="eyebrow">{eyebrow}</p>
        <h1>{title}</h1>
        {children ? <p className="muted">{children}</p> : null}
      </div>
      {action}
    </div>
  );
}
