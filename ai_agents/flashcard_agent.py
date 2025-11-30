import json
from agents.llm_client import LLM

llm = LLM()

FLASHCARD_PROMPT = """
Generate {N} educational flashcards on the topic "{TOPIC}".

RETURN JSON ONLY:
[
  {{ "front": "Question?", "back": "Short answer." }},
  ...
]
"""

def generate_flashcards(topic: str, n: int):
    raw = llm.ask(FLASHCARD_PROMPT.format(TOPIC=topic, N=n))
    try:
        return json.loads(raw)
    except:
        return [
            {"front": f"What is {topic}?", "back": f"Simple explanation of {topic}."}
            for _ in range(n)
        ]
