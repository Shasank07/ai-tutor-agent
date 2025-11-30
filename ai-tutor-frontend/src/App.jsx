// src/App.jsx
import { useState } from "react";

const API = "http://localhost:8000";

async function post(url, body) {
  const res = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!res.ok) {
    const txt = await res.text();
    throw new Error(`HTTP ${res.status} - ${txt}`);
  }
  return await res.json();
}

function dedupeQuestions(qs) {
  const seen = new Set();
  const out = [];
  for (const q of qs) {
    const key = (q.question || "").trim().toLowerCase();
    if (!key || seen.has(key)) continue;
    seen.add(key);
    out.push(q);
  }
  return out;
}

export default function App() {
  const [step, setStep] = useState("pretest");
  const [chapterFile, setChapterFile] = useState("force_and_pressure.txt");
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
  const [error, setError] = useState("");

  // -------------------- PRETEST ------------------------
  async function handlePretest() {
    setError("");
    setLoading(true);
    try {
      const data = await post(`${API}/pretest`, {
        student_id: "S1",
        chapter_file: chapterFile,
        n_questions: Number(nQuestions) || 5,
      });

      // ensure normalized structure: choices are full text (not "A","B"...)
      let qlist = data.quiz || [];
      qlist = qlist.map((q, idx) => ({
        id: q.id || `Q${idx + 1}`,
        question: q.question || q.q || `Question ${idx + 1}`,
        choices: Array.isArray(q.choices) ? q.choices : (q.choices_text ? q.choices_text : ["A", "B", "C", "D"]).slice(0,4),
        answer: q.answer || q.correct_answer || "",
      }));

      qlist = dedupeQuestions(qlist);
      setQuiz(qlist);
      setQuizId(data.quiz_id || null);
      setAnswers({});
      setScoreResult(null);
      setWeakTopics([]);
      setStep("quiz");
    } catch (err) {
      console.error(err);
      setError(String(err));
    } finally {
      setLoading(false);
    }
  }

  // -------------------- SUBMIT ANSWERS ------------------------
  async function handleSubmitAnswers() {
    setError("");
    setLoading(true);
    try {
      const data = await post(`${API}/submit_answers`, {
        student_id: "S1",
        quiz_id: quizId,
        answers,
      });
      setScoreResult({ score: data.score, total: data.total, details: data.details });
      setWeakTopics(data.weak_topics || []);
      setStep("results");
    } catch (err) {
      console.error(err);
      setError(String(err));
    } finally {
      setLoading(false);
    }
  }

  // -------------------- EXPLAIN TOPIC ------------------------
  async function handleExplain(topic) {
    setError("");
    setLoading(true);
    try {
      const data = await post(`${API}/explain`, {
        topic,
        student_level: "class_8",
      });
      setExplanation(data);
      setStep("explain");
    } catch (err) {
      console.error(err);
      setError(String(err));
    } finally {
      setLoading(false);
    }
  }

  // -------------------- FLASHCARDS ------------------------
  async function handleFlashcards(topic) {
    setError("");
    setLoading(true);
    try {
      const data = await post(`${API}/flashcards`, { topic, n: 3 });
      setFlashcards(data.cards || data.cards || []);
      setStep("flashcards");
    } catch (err) {
      console.error(err);
      setError(String(err));
    } finally {
      setLoading(false);
    }
  }

  // -------------------- REMEDIAL QUIZ ------------------------
  async function handleRemedial(topic) {
    setError("");
    setLoading(true);
    try {
      const data = await post(`${API}/remedial_quiz`, { topic, n: 3 });
      setRemedialQuiz(data);
      setStep("remedial");
    } catch (err) {
      console.error(err);
      setError(String(err));
    } finally {
      setLoading(false);
    }
  }

  // -------------------- TEACHER SUMMARY ------------------------
  async function handleTeacherSummary() {
    setError("");
    setLoading(true);
    try {
      const res = await fetch(`${API}/teacher_summary/S1`);
      if (!res.ok) throw new Error(await res.text());
      const data = await res.json();
      setTeacherSummary(data);
      setStep("summary");
    } catch (err) {
      console.error(err);
      setError(String(err));
    } finally {
      setLoading(false);
    }
  }

  // ---------- UI / Layout ----------
  const headerClass = "text-3xl font-bold mb-4 text-center text-indigo-700";

  if (step === "pretest")
    return (
      <div className="p-8 max-w-3xl mx-auto">
        <h1 className={headerClass}>AI Tutor — Pretest</h1>
        {error && <div className="bg-red-100 p-2 mb-4 text-red-700 rounded">{error}</div>}
        <div className="bg-white p-6 rounded shadow mb-4">
          <label className="block mb-2 font-medium">Chapter file</label>
          <input className="border p-2 w-full mb-3" value={chapterFile} onChange={(e) => setChapterFile(e.target.value)} />

          <label className="block mb-2 font-medium">Number of questions</label>
          <input className="border p-2 w-28 mb-4" type="number" value={nQuestions} onChange={(e) => setNQuestions(e.target.value)} />

          <div className="flex gap-3">
            <button onClick={handlePretest} disabled={loading} className="bg-indigo-600 text-white p-2 rounded flex-1">
              {loading ? "Generating..." : "Generate Quiz"}
            </button>
            <button onClick={handleTeacherSummary} className="bg-gray-200 p-2 rounded">Teacher Summary</button>
          </div>
        </div>

        <div className="text-sm text-gray-600">
          Pro tip: Use `force_and_pressure.txt` in data/chapters. If the quiz outputs short/duplicated questions, regenerate with higher n.
        </div>
      </div>
    );

  if (step === "quiz")
    return (
      <div className="p-8 max-w-3xl mx-auto">
        <h1 className={headerClass}>Answer the Questions</h1>
        {quiz.length === 0 && <div className="p-4 bg-yellow-50 rounded">No quiz found — generate again.</div>}

        {quiz.map((q) => (
          <div key={q.id} className="mb-6 p-4 border rounded bg-white shadow-sm">
            <div className="font-semibold mb-2">{q.id}. {q.question}</div>
            <div className="grid grid-cols-1 gap-2">
              {q.choices.map((c, i) => {
                const label = ["A","B","C","D"][i] || String(i+1);
                return (
                  <label key={i} className="flex items-center gap-3">
                    <input
                      type="radio"
                      name={q.id}
                      value={label}
                      checked={answers[q.id] === label}
                      onChange={(e) => setAnswers({ ...answers, [q.id]: e.target.value })}
                    />
                    <span>{label}. {c}</span>
                  </label>
                );
              })}
            </div>
          </div>
        ))}

        <div className="flex gap-3">
          <button onClick={handleSubmitAnswers} className="bg-green-600 text-white p-2 rounded flex-1">Submit Answers</button>
          <button onClick={() => setStep("pretest")} className="bg-gray-200 p-2 rounded">Back</button>
        </div>
      </div>
    );

  if (step === "results")
    return (
      <div className="p-8 max-w-3xl mx-auto">
        <h1 className={headerClass}>Results</h1>

        {scoreResult && (
          <div className="bg-white p-4 rounded shadow mb-4">
            <div className="text-xl font-bold mb-2">Score: {scoreResult.score}/{scoreResult.total}</div>

            <div className="mb-3">
              <h3 className="font-semibold">Per-question</h3>
              <ul>
                {scoreResult.details.map((d) => (
                  <li key={d.id} className="p-2 border-b">
                    <div className="flex justify-between">
                      <div>
                        <div className="font-medium">{d.id} — {d.question}</div>
                        <div className="text-sm text-gray-600">Your answer: <span className="font-medium">{d.user_answer ?? "-"}</span></div>
                      </div>
                      <div className="text-right">
                        <div>Correct: <span className="font-semibold">{d.correct_answer}</span></div>
                        <div className={d.is_correct ? "text-green-600" : "text-red-600"}>{d.is_correct ? "✓ Correct" : "✕ Wrong"}</div>
                      </div>
                    </div>
                  </li>
                ))}
              </ul>
            </div>

            <div>
              <h3 className="font-semibold">Weak topics</h3>
              <div className="flex gap-2 mt-2">
                {(weakTopics.length === 0) ? <div className="text-sm text-gray-500">None detected</div> :
                  weakTopics.map((t) => (
                    <div key={t} className="bg-yellow-100 px-3 py-1 rounded">
                      <span className="font-medium">{t}</span>
                      <button onClick={() => handleExplain(t)} className="ml-2 text-xs bg-blue-500 text-white px-2 rounded">Explain</button>
                      <button onClick={() => handleFlashcards(t)} className="ml-2 text-xs bg-purple-500 text-white px-2 rounded">Flashcards</button>
                      <button onClick={() => handleRemedial(t)} className="ml-2 text-xs bg-red-500 text-white px-2 rounded">Remedial</button>
                    </div>
                  ))
                }
              </div>
            </div>
          </div>
        )}

        <div className="flex gap-3">
          <button onClick={() => setStep("pretest")} className="bg-indigo-600 text-white p-2 rounded">New Quiz</button>
          <button onClick={() => setStep("summary")} className="bg-gray-200 p-2 rounded" onMouseUp={handleTeacherSummary}>Teacher Summary</button>
        </div>
      </div>
    );

  if (step === "explain")
    return (
      <div className="p-8 max-w-3xl mx-auto">
        <h1 className={headerClass}>{explanation?.topic ?? "Explanation"}</h1>
        <div className="bg-white p-4 rounded shadow">
          {(explanation?.micro_lesson || []).map((m, i) => (
            <p key={i} className="mb-2">• {m}</p>
          ))}
        </div>

        <div className="mt-4 flex gap-3">
          <button onClick={() => setStep("results")} className="bg-gray-700 text-white p-2 rounded">Back</button>
        </div>
      </div>
    );

  if (step === "flashcards")
    return (
      <div className="p-8 max-w-3xl mx-auto">
        <h1 className={headerClass}>Flashcards</h1>
        <div className="grid grid-cols-1 gap-3">
          {flashcards.map((c, i) => (
            <div key={i} className="bg-white p-4 rounded shadow">
              <div className="font-semibold text-indigo-600">Q: {c.front}</div>
              <div className="mt-2 text-gray-700">A: {c.back}</div>
            </div>
          ))}
        </div>
        <div className="mt-4">
          <button onClick={() => setStep("results")} className="bg-gray-700 text-white p-2 rounded">Back</button>
        </div>
      </div>
    );

  if (step === "remedial")
    return (
      <div className="p-8 max-w-3xl mx-auto">
        <h1 className={headerClass}>Remedial Quiz — {remedialQuiz?.topic}</h1>
        <form className="bg-white p-4 rounded shadow space-y-4">
          {(remedialQuiz?.quiz || []).map((q) => (
            <div key={q.id} className="p-3 border rounded">
              <div className="font-medium mb-2">{q.question}</div>
              <div className="grid gap-2">
                {q.choices.map((c, i) => {
                  const label = ["A","B","C","D"][i] || String(i+1);
                  return (
                    <label key={i} className="flex items-center gap-3">
                      <input type="radio" name={`rem-${q.id}`} />
                      <span>{label}. {c}</span>
                    </label>
                  );
                })}
              </div>
            </div>
          ))}
          <div className="flex gap-3">
            <button type="button" onClick={() => setStep("results")} className="bg-gray-700 text-white p-2 rounded">Back</button>
          </div>
        </form>
      </div>
    );

  if (step === "summary")
    return (
      <div className="p-8 max-w-3xl mx-auto">
        <h1 className={headerClass}>Teacher Summary</h1>
        <div className="bg-white p-4 rounded shadow">
          <div className="mb-3">
            <div><strong>Student:</strong> {teacherSummary?.student_id ?? "S1"}</div>
            <div><strong>Generated:</strong> {teacherSummary?.generated_at ?? "-"}</div>
          </div>

          <div className="mb-3">
            <h3 className="font-semibold">Recent activity</h3>
            <ul className="mt-2 space-y-2">
              {(teacherSummary?.recent_activity || []).slice().reverse().map((r, i) => (
                <li key={i} className="p-2 border rounded flex justify-between">
                  <div>
                    <div className="font-medium">{r.topic ?? r.quiz_id ?? "activity"}</div>
                    <div className="text-sm text-gray-600">Score: {r.score}/{r.total}</div>
                  </div>
                  <div className="text-sm text-gray-500">{new Date(r.ts).toLocaleString()}</div>
                </li>
              ))}
            </ul>
          </div>

          <div>
            <h3 className="font-semibold">Weak / Strong topics</h3>
            <div className="flex gap-2 mt-2">
              {(teacherSummary?.weak_topics || []).map((t) => <span key={t} className="bg-red-100 px-3 py-1 rounded">{t}</span>)}
              {(teacherSummary?.strong_topics || []).map((t) => <span key={t} className="bg-green-100 px-3 py-1 rounded">{t}</span>)}
            </div>
          </div>
        </div>

        <div className="mt-4">
          <button onClick={() => setStep("pretest")} className="bg-indigo-600 text-white p-2 rounded">Back to Pretest</button>
        </div>
      </div>
    );

  return null;
}
