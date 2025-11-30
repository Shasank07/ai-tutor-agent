from fastapi import FastAPI
from pydantic import BaseModel
from agents.assessment_agent import generate_quiz, score_mcq
from agents.explain_agent import explain_topic
from agents.flashcard_agent import generate_flashcards
from agents.remediation_agent import remediate_topic

import uuid

app = FastAPI()

QUIZ_DB = {}
RESULTS_DB = {}

class PretestReq(BaseModel):
    student_id: str
    chapter_file: str
    n_questions: int

@app.post("/pretest")
def pretest(req: PretestReq):
    with open(req.chapter_file, "r", encoding="utf-8") as f:
        text = f.read()
    quiz_id, quiz = generate_quiz(text, n=req.n_questions)
    QUIZ_DB[quiz_id] = quiz
    return {"quiz_id": quiz_id, "quiz": quiz}


class SubmitReq(BaseModel):
    student_id: str
    quiz_id: str
    answers: dict

@app.post("/submit_answers")
def submit_answers(req: SubmitReq):
    quiz = QUIZ_DB.get(req.quiz_id, [])
    score = score_mcq(quiz, req.answers)

    RESULTS_DB.setdefault(req.student_id, []).append({
        "ts": "timestamp",
        "student": req.student_id,
        "quiz_id": req.quiz_id,
        "score": score,
        "total": len(quiz)
    })

    return {"score": score, "total": len(quiz)}


@app.get("/teacher_summary/{student_id}")
def teacher_summary(student_id: str):
    return {"student_id": student_id, "recent_activity": RESULTS_DB.get(student_id, [])}


class ExplainReq(BaseModel):
    topic: str
    student_level: str

@app.post("/explain")
def explain(req: ExplainReq):
    return explain_topic(req.topic)


class FlashReq(BaseModel):
    topic: str
    n: int

@app.post("/flashcards")
def flashcards(req: FlashReq):
    cards = generate_flashcards(req.topic, req.n)
    return {"topic": req.topic, "cards": cards}


class RemedialReq(BaseModel):
    topic: str
    n: int

@app.post("/remedial_quiz")
def remedial_quiz(req: RemedialReq):
    quiz = remediate_topic(req.topic, req.n)
    return {"topic": req.topic, "quiz": quiz}
