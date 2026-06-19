import { motion } from "framer-motion";
import { Link, useNavigate } from "react-router-dom";
import { useAppStore } from "../store/useAppStore";

export default function Landing() {
  const isAuthenticated = useAppStore((state) => !!state.accessToken);
  const navigate = useNavigate();

  const handleClick = () => {
    if (isAuthenticated) {
      navigate("/analyse/new");
    } else {
      navigate("/register");
    }
  };

  return (
    <>
      <section className="hero">
        <motion.div initial={{ opacity: 0, y: 18 }} animate={{ opacity: 1, y: 0 }}>
          <p className="eyebrow">AI Resume JD Matcher</p>
          <h1>Know exactly why you did not get the callback.</h1>
          <p>
            Upload your resume, paste a job description, and get a semantic match score,
            skill gap report, hiring manager review, and truthful bullet rewrites.
          </p>
          <button className="button" onClick={handleClick}>
            {isAuthenticated ? "Analyse My Resume" : "Get Started - Register"}
          </button>
          {!isAuthenticated && (
            <p style={{ marginTop: "12px" }}>
              Already have an account? <Link to="/login" style={{ color: "#2563eb" }}>Login here</Link>
            </p>
          )}
        </motion.div>
      </section>
      <section className="grid three">
        <div className="card">
          <h3>1. Parse</h3>
          <p className="muted">PDF/DOCX resume parsing with skills, contact details, education, and experience extraction.</p>
        </div>
        <div className="card">
          <h3>2. Score</h3>
          <p className="muted">Bi-encoder recall and cross-encoder precision with section-weighted scoring.</p>
        </div>
        <div className="card">
          <h3>3. Rewrite</h3>
          <p className="muted">Groq Llama rewrites weak bullets without inventing facts and explains every change.</p>
        </div>
      </section>
    </>
  );
}
