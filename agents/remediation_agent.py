import json
from .llm_wrapper import LLMWrapper
from .json_repair_agent import repair_json

llm = LLMWrapper()

PROMPT = """
Create {N} remedial MCQs for weak students on topic "{TOPIC}".

Return ONLY JSON ARRAY:
[
  {
    "id": "Q1",
    "question": "...",
    "choices": ["A","B","C","D"],
    "answer": "A"
  }
]
"""

def remediate_topic(topic, n):
    raw = llm.ask(PROMPT.format(TOPIC=topic, N=n))
    data = repair_json(raw)

    if not data:
        data = []
        for i in range(n):
            data.append({
                "id": f"Q{i+1}",
                "question": f"What is {topic}?",
                "choices": ["Correct", "Wrong1", "Wrong2", "Wrong3"],
                "answer": "A"
            })

    return data
