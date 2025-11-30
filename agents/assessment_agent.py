from agents.llm_wrapper import LLM
import json
import uuid

llm = LLM()

MCQ_PROMPT = """
You are an AI tutor. Generate {N} STRONGLY NON-REPEATING MCQs based on the chapter text.

Rules:
- Every question MUST be different.
- NO question should repeat wording or meaning of another.
- Questions must be conceptual and based on the given text.
- All options must be different.
- Absolutely NO explanation.
- Return ONLY a VALID JSON array.

Strict JSON Format:
[
  {{
    "id": "Q1",
    "question": "Conceptual question?",
    "choices": ["Option A", "Option B", "Option C", "Option D"],
    "answer": "A"
  }},
  ...
]

TEXT:
"{TEXT}"
"""

def generate_quiz(chapter_text, n):
    prompt = MCQ_PROMPT.format(N=n, TEXT=chapter_text[:4000])
    raw = llm.ask(prompt)

    # Try to load JSON
    try:
        data = json.loads(raw)

        # If JSON is not a list of dicts → fallback
        if not isinstance(data, list):
            raise ValueError

        cleaned = []
        used_questions = set()

        for i, q in enumerate(data):
            question = q.get("question", "").strip()

            # Skip empty or duplicate questions
            if not question or question in used_questions:
                continue

            choices = q.get("choices", [])
            if not isinstance(choices, list) or len(choices) != 4:
                continue

            cleaned.append({
                "id": f"Q{i+1}",
                "question": question,
                "choices": choices,
                "answer": q.get("answer", "A")
            })

            used_questions.add(question)

            # Stop once we have N usable MCQs
            if len(cleaned) == n:
                break

        # Fallback if cleaned list too small
        if len(cleaned) < n:
            raise ValueError

        quiz_id = str(uuid.uuid4())
        return quiz_id, cleaned

    except Exception:
        # HARD FALLBACK — safe MCQs
        fallback = [{
            "id": f"Q{i+1}",
            "question": "What is force?",
            "choices": ["Push or pull", "Only push", "Only pull", "None"],
            "answer": "A"
        } for i in range(n)]

        quiz_id = str(uuid.uuid4())
        return quiz_id, fallback


def score_mcq(quiz, answers):
    score = 0
    for q in quiz:
        if answers.get(q["id"], None) == q["answer"]:
            score += 1
    return score
