import React, { useState, useEffect } from "react";
import { motion } from "framer-motion";
import { postJson, getJson } from "./api";

function Header() {
  return (
    <header className="header">
      <div className="brand">AI Tutor — Class 8</div>
      <nav>
        <a href="#" className="navlink">Pretest</a>
      </nav>
    </header>
  );
}

/* Reusable button */
function Btn({ children, ...props }) {
  return (
    <button className="btn" {...props}>
      {children}
    </button>
  );
}

export default function App() {
  const [step, setStep] = useState("pretest");
  const [chapterFile, setChapterFile] = useState("data/chapters/force_and_pressure.txt");
  const [nQuestions, setNQuestions] = useState(5);

  const [quiz, setQuiz] = useState([]);
  const [quizId, setQuizId] = useState(null);
  const [answers, setAnswers] = useState({});
  const [scoreResult, setScoreResult] = useState(null);
  const [weakTopics, setWeakTopics] = useState([]);
  const [explanation, setExplanation] = useState(null);
  const [flashcards, setFlashcards] = useState([]);
  const [remedialQuiz, setRemedialQuiz] = useState(null);
  const [teacherSummary, setTeacherSummary] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  /* ---------- Pretest ---------- */
  async function handlePretest() {
    setError(null);
    setLoading(true);
    try {
      const payload = {
        student_id: "S1",
        chapter_file: chapterFile.split("/").pop(), // backend expects filename
        n_questions: Number(nQuestions),
      };
      const data = await postJson("/pretest", payload);
      // some backends return quiz array directly or nested — normalize
      const q = Array.isArray(data.quiz) ? data.quiz : (Array.isArray(data) ? data : []);
      setQuiz(q);
      setQuizId(data.quiz_id || data.quizId);
      setStep("quiz");
      setAnswers({});
      setScoreResult(null);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  /* ---------- Submit Answers ---------- */
  async function handleSubmitAnswers() {
    setError(null);
    setLoading(true);
    try {
      const data = await postJson("/submit_answers", {
        student_id: "S1",
        quiz_id: quizId,
        answers,
      });
      setScoreResult({ score: data.score, total: data.total, details: data.details });
      setWeakTopics(data.weak_topics || []);
      setStep("results");
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  /* ---------- Explain ---------- */
  async function handleExplain(topic) {
    setError(null);
    setLoading(true);
    try {
      const data = await postJson("/explain", { topic, student_level: "class_8" });
      setExplanation(data);
      setStep("explain");
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  /* ---------- Flashcards ---------- */
  async function handleFlashcards(topic) {
    setError(null);
    setLoading(true);
    try {
      const data = await postJson("/flashcards", { topic, n: 3 });
      setFlashcards(data.cards || data.cards || data);
      setStep("flashcards");
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  /* ---------- Remedial ---------- */
  async function handleRemedial(topic) {
    setError(null);
    setLoading(true);
    try {
      const data = await postJson("/remedial_quiz", { topic, n: 3 });
      setRemedialQuiz(data.quiz || data);
      setStep("remedial");
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  /* ---------- Teacher summary ---------- */
  async function handleTeacherSummary() {
    setError(null);
    setLoading(true);
    try {
      const data = await getJson("/teacher_summary/S1");
      setTeacherSummary(data);
      setStep("summary");
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  /* UI: loading / error */
  const Overlay = () =>
    loading ? (
      <div className="overlay">
        <div className="loader" />
      </div>
    ) : null;

  return (
    <div className="app">
      <Header />
      <div className="container">
        <motion.div
          key={step}
          initial={{ opacity: 0, y: 8 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0 }}
          transition={{ duration: 0.25 }}
        >
          {error && <div className="error">{error}</div>}

          {step === "pretest" && (
            <div className="card">
              <h2>Generate Pretest</h2>
              <label>Chapter filename (from data/chapters)</label>
              <input className="input" value={chapterFile} onChange={(e)=>setChapterFile(e.target.value)} />
              <label>Number of questions</label>
              <input className="input" type="number" value={nQuestions} onChange={(e)=>setNQuestions(e.target.value)} />
              <Btn onClick={handlePretest}>Generate Quiz</Btn>
              <p className="muted">Tip: backend expects filename e.g. <code>force_and_pressure.txt</code>. Keep backend running.</p>
            </div>
          )}

          {step === "quiz" && (
            <div className="card wide">
              <h2>Answer the Questions</h2>
              {quiz.length === 0 && <p>No quiz found.</p>}
              {quiz.map((q, idx) => (
                <div key={q.id || idx} className="question">
                  <div className="qtitle"><strong>{q.id || `Q${idx+1}`}</strong>. {q.question}</div>
                  <div className="choices">
                    {(q.choices || []).map((c, i) => {
                      const val = ["A","B","C","D"][i] || String(i+1);
                      return (
                        <label key={i} className="choice">
                          <input
                            type="radio"
                            name={q.id || idx}
                            value={val}
                            checked={answers[q.id] === val}
                            onChange={(e)=> setAnswers(prev => ({ ...prev, [q.id || idx]: e.target.value }))}
                          />
                          <span className="choice-text"><strong>{val}.</strong> {c}</span>
                        </label>
                      );
                    })}
                  </div>
                </div>
              ))}
              <div className="row">
                <Btn onClick={() => setStep("pretest")} className="ghost">Back</Btn>
                <Btn onClick={handleSubmitAnswers}>Submit Answers</Btn>
              </div>
            </div>
          )}

          {step === "results" && scoreResult && (
            <div className="card wide">
              <h2>Results</h2>
              <div className="score">Score: {scoreResult.score}/{scoreResult.total}</div>

              <h3>Weak topics</h3>
              <div className="chip-row">
                {weakTopics.length === 0 && <div className="muted">No weak topics detected.</div>}
                {weakTopics.map(t => (
                  <div key={t} className="chip">
                    {t}
                    <div className="chip-actions">
                      <button onClick={()=>handleExplain(t)} className="small">Explain</button>
                      <button onClick={()=>handleFlashcards(t)} className="small">Flashcards</button>
                      <button onClick={()=>handleRemedial(t)} className="small">Remedial</button>
                    </div>
                  </div>
                ))}
              </div>

              <div className="row">
                <Btn onClick={()=> setStep("quiz")} className="ghost">Back to Quiz</Btn>
                <Btn onClick={handleTeacherSummary}>Teacher Summary</Btn>
              </div>
            </div>
          )}

          {step === "explain" && explanation && (
            <div className="card">
              <h2 style={{textTransform:"capitalize"}}>{explanation.topic || "Topic"}</h2>
              {Array.isArray(explanation.micro_lesson) ? explanation.micro_lesson.map((m,i)=> (
                <p key={i} className="micro">{i+1}. {m}</p>
              )) : <p>{explanation.micro_lesson}</p>}
              <p className="muted">{explanation.short_summary}</p>
              <div className="row">
                <Btn onClick={()=> setStep("results")} className="ghost">Back</Btn>
              </div>
            </div>
          )}

          {step === "flashcards" && (
            <div className="card">
              <h2>Flashcards</h2>
              <div className="grid-cards">
                {flashcards.map((c,i) => (
                  <motion.div className="flashcard" key={i} whileHover={{ scale: 1.02 }}>
                    <div className="front">{c.front}</div>
                    <div className="back">{c.back}</div>
                  </motion.div>
                ))}
              </div>
              <Btn onClick={()=> setStep("results")}>Back</Btn>
            </div>
          )}

          {step === "remedial" && remedialQuiz && (
            <div className="card wide">
              <h2>Remedial Quiz — {remedialQuiz.topic || ""}</h2>
              {remedialQuiz.quiz ? remedialQuiz.quiz.map((q,i)=> (
                <div key={i} className="question">
                  <div className="qtitle">{q.question}</div>
                  <div>{(q.choices||[]).map((c,ii)=>(<div key={ii} className="muted">- {c}</div>))}</div>
                </div>
              )) : (remedialQuiz || []).map((q,i)=> (
                <div key={i} className="question">{q.question}</div>
              ))}
              <Btn onClick={()=> setStep("results")}>Back</Btn>
            </div>
          )}

          {step === "summary" && teacherSummary && (
            <div className="card">
              <h2>Teacher Summary</h2>
              <pre className="pre">{JSON.stringify(teacherSummary, null, 2)}</pre>
              <Btn onClick={()=> setStep("results")}>Back</Btn>
            </div>
          )}
        </motion.div>
      </div>

      <Overlay />
      <footer className="footer">Made for competition — Backend-first, polished UI</footer>
    </div>
  );
}
