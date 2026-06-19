import { useState } from "react";
import { useDropzone } from "react-dropzone";
import { useMutation } from "react-query";
import { useNavigate } from "react-router-dom";

import { api } from "../api/client";
import PageHead from "../components/PageHead";
import { useAppStore } from "../store/useAppStore";

export default function NewAnalysis() {
  const [resumeText, setResumeText] = useState(sampleResume);
  const [resumeTitle, setResumeTitle] = useState("Demo Resume");
  const [jdText, setJdText] = useState(sampleJd);
  const [depth, setDepth] = useState("deep");
  const [uploading, setUploading] = useState(false);
  const setLatestAnalysis = useAppStore((state) => state.setLatestAnalysis);
  const navigate = useNavigate();

  const dropzone = useDropzone({
    accept: { "text/plain": [".txt"], "application/pdf": [".pdf"], "application/vnd.openxmlformats-officedocument.wordprocessingml.document": [".docx"] },
    onDrop: async ([file]) => {
      if (!file) return;
      setResumeTitle(file.name);
      setUploading(true);
      try {
        const formData = new FormData();
        formData.append("file", file);
        formData.append("title", file.name);
        const { data } = await api.post("/resumes/upload/", formData, {
          headers: { "Content-Type": "multipart/form-data" }
        });
        setResumeText(data.raw_text);
      } catch (err) {
        console.error(err);
      } finally {
        setUploading(false);
      }
    }
  });

  const mutation = useMutation(async () => {
    const { data } = await api.post("/analyses/run/", {
      resume_text: resumeText,
      resume_title: resumeTitle,
      jd_text: jdText,
      depth
    });
    return data;
  }, {
    onSuccess: (analysis) => {
      setLatestAnalysis(analysis);
      navigate(`/analyse/${analysis.id}`);
    }
  });

  return (
    <>
      <PageHead eyebrow="Star Page" title="New Analysis">
        Drag in a resume, paste a JD, choose depth, and generate the match report.
      </PageHead>
      <section className="grid two">
        <div className="card">
          <h3>Resume</h3>
          <br />
          <div {...dropzone.getRootProps()} className="dropzone">
            <input {...dropzone.getInputProps()} />
            <div>{uploading ? "Extracting text from resume..." : "Drop PDF/DOCX/TXT resume here, or paste below"}</div>
          </div>
          <div className="field">
            <label>Resume title</label>
            <input value={resumeTitle} onChange={(event) => setResumeTitle(event.target.value)} />
          </div>
          <div className="field">
            <label>Resume text</label>
            <textarea value={resumeText} onChange={(event) => setResumeText(event.target.value)} />
          </div>
        </div>
        <div className="card">
          <h3>Job Description</h3>
          <br />
          <div className="field">
            <label>Depth</label>
            <select value={depth} onChange={(event) => setDepth(event.target.value)}>
              <option value="quick">Quick</option>
              <option value="deep">Deep</option>
              <option value="expert">Expert</option>
            </select>
          </div>
          <div className="field">
            <label>JD text</label>
            <textarea value={jdText} onChange={(event) => setJdText(event.target.value)} />
          </div>
          <button className="button" onClick={() => mutation.mutate()} disabled={mutation.isLoading}>
            {mutation.isLoading ? "Analysing..." : "Run Match Analysis"}
          </button>
          {mutation.error ? <p className="red pill">{mutation.error.message}</p> : null}
        </div>
      </section>
    </>
  );
}

const sampleResume = `Aarav Sharma
aarav@example.com
Skills: Python, React, Django, PostgreSQL, Redis, Docker, LangChain, AWS, Pytest
Experience
- Built a resume screening dashboard using Python, React, PostgreSQL, and Redis for recruiters.
- Implemented REST API endpoints in Django, improving review turnaround by 35%.
- Created NLP preprocessing jobs to classify candidate skills and job title signals.
Education
B.Tech Computer Science`;

const sampleJd = `Position: Machine Learning Engineer
Company: Northstar AI
We need Python, React, Django, PostgreSQL, Redis, Docker, LangChain, AWS, testing, Celery, Kubernetes, sentence-transformers, and NLP product experience.`;
