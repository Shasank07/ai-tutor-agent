import json
from agents.llm_client import LLM

llm = LLM()

REMEDY_PROMPT = """
Create {N} simple remedial MCQs to teach the topic "{TOPIC}" to a weak student.

RETURN JSON ONLY:
[
  {{
    "id": "Q1",
    "question": "...",
    "choices": ["A. ...", "B. ...", "C. ...", "D. ..."],
    "answer": "A"
  }}
]
"""

def remediate_topic(topic: str, n: int):
    raw = llm.ask(REMEDY_PROMPT.format(TOPIC=topic, N=n))

    try:
        return json.loads(raw)
    except:
        return [
            {
                "id": f"Q{i+1}",
                "question": f"What is {topic}?",
                "choices": ["A. Correct", "B. Wrong", "C. Wrong", "D. Wrong"],
                "answer": "A"
            }
            for i in range(n)
        ]
