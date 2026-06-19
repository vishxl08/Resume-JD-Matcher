export default function ScoreRing({ score }) {
  const color = score >= 70 ? "#0f8b61" : score >= 40 ? "#b7791f" : "#c2410c";
  return (
    <div
      style={{
        width: 164,
        aspectRatio: "1",
        borderRadius: "50%",
        display: "grid",
        placeItems: "center",
        background: `conic-gradient(${color} ${score}%, #e7edf5 0)`,
        position: "relative"
      }}
    >
      <div style={{ position: "absolute", inset: 16, background: "white", borderRadius: "50%" }} />
      <strong style={{ position: "relative", fontSize: 42 }}>{score}</strong>
    </div>
  );
}
