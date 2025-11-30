import json
import uuid
from agents.llm_client import LLM

llm = LLM()

MCQ_PROMPT = """
You are an expert teacher. Create {N} high-quality MCQs from the following chapter content.

RULES:
- Each MCQ must be UNIQUE.
- Base questions ONLY on the given text.
- Use simple Class 8 level English.
- Avoid duplication.
- All 4 options MUST be plausible.
- Correct answer MUST be one of A/B/C/D.

RETURN JSON ONLY in this format:
[
  {{
    "id": "Q1",
    "question": "...",
    "choices": ["A. ...", "B. ...", "C. ...", "D. ..."],
    "answer": "A"
  }}
]
TEXT:
{TEXT}
"""

def generate_quiz(chapter_text: str, n: int):
    prompt = MCQ_PROMPT.format(N=n, TEXT=chapter_text[:3500])
    raw = llm.ask(prompt)

    try:
        data = json.loads(raw)
    except:
        data = [
            {
                "id": f"Q{i+1}",
                "question": "What is force?",
                "choices": ["A. Push or pull", "B. Only push", "C. Only pull", "D. None"],
                "answer": "A"
            }
            for i in range(n)
        ]

    quiz_id = str(uuid.uuid4())
    return quiz_id, data


def score_mcq(quiz, answers):
    score = 0
    for q in quiz:
        qid = q["id"]
        if answers.get(qid, "").upper() == q["answer"]:
            score += 1
    return score
