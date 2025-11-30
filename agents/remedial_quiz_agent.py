from agents.llm_wrapper import LLM
import uuid
import json

llm = LLM()

PROMPT = """
Generate {N} simple remedial MCQs for topic "{TOPIC}".
Strict JSON:

[
  {{
    "id": "Q1",
    "question": "...",
    "choices": ["A","B","C","D"],
    "answer": "A"
  }},
  ...
]
"""

def remediate_topic(topic, n):
    raw = llm.ask(PROMPT.format(TOPIC=topic, N=n))
    try:
        return json.loads(raw)
    except:
        return [
            {
                "id": f"Q{i+1}",
                "question": f"What is {topic}?",
                "choices": ["Correct", "Wrong1", "Wrong2", "Wrong3"],
                "answer": "A"
            } for i in range(n)
        ]
