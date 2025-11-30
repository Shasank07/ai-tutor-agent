from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from agents.assessment_agent import generate_quiz, score_mcq
from agents.explain_agent import explain_topic
from agents.flashcard_agent import generate_flashcards
from agents.remedial_quiz_agent import remediate_topic

app = FastAPI()

# =======================================================
#   FIXED: ENABLE FULL CORS FOR FRONTEND
# =======================================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],          # allow any frontend
    allow_credentials=True,
    allow_methods=["*"],          # <-- REQUIRED for OPTIONS
    allow_headers=["*"],          # <-- REQUIRED for fetch()
)

# =======================================================
#   IN-MEMORY DBs
# =======================================================
QUIZ_DB = {}
RESULTS_DB = {}

# =======================================================
#   MODELS
# =======================================================
class PretestReq(BaseModel):
    student_id: str
    chapter_file: str
    n_questions: int


class SubmitReq(BaseModel):
    student_id: str
    quiz_id: str
    answers: dict


class ExplainReq(BaseModel):
    topic: str
    student_level: str


class FlashReq(BaseModel):
    topic: str
    n: int


class RemedialReq(BaseModel):
    topic: str
    n: int


# =======================================================
#   ENDPOINTS
# =======================================================

@app.post("/pretest")
def pretest(req: PretestReq):
    # Read chapter
    with open(req.chapter_file, "r", encoding="utf-8") as f:
        text = f.read()

    quiz_id, quiz = generate_quiz(text, req.n_questions)
    QUIZ_DB[quiz_id] = quiz
    return {"quiz_id": quiz_id, "quiz": quiz}


@app.post("/submit_answers")
def submit_answers(req: SubmitReq):
    quiz = QUIZ_DB.get(req.quiz_id)

    if not quiz:
        return {"error": "Invalid quiz_id"}

    score = score_mcq(quiz, req.answers)

    RESULTS_DB.setdefault(req.student_id, []).append({
        "quiz_id": req.quiz_id,
        "score": score,
        "total": len(quiz)
    })

    return {"score": score, "total": len(quiz)}


@app.get("/teacher_summary/{student_id}")
def teacher_summary(student_id: str):
    return {"student_id": student_id, "recent_activity": RESULTS_DB.get(student_id, [])}


@app.post("/explain")
def explain(req: ExplainReq):
    return explain_topic(req.topic)


@app.post("/flashcards")
def flashcards(req: FlashReq):
    cards = generate_flashcards(req.topic, req.n)
    return {"topic": req.topic, "cards": cards}


@app.post("/remedial_quiz")
def remedial_quiz(req: RemedialReq):
    quiz = remediate_topic(req.topic, req.n)
    return {"topic": req.topic, "quiz": quiz}


# =======================================================
#   SERVER BOOT
# =======================================================
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
