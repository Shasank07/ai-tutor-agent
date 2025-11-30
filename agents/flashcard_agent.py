from agents.llm_wrapper import LLM
import json

llm = LLM()

PROMPT = """
You are an AI flashcard generator.

Generate {N} UNIQUE flashcards for the topic "{TOPIC}".

Return STRICT JSON ONLY.
NO explanations. NO extra words.

FORMAT (escape braces intentionally):
[
  {{
    "front": "question side",
    "back": "answer side"
  }},
  ...
]
"""

def generate_flashcards(topic, n):
    prompt = PROMPT.format(N=n, TOPIC=topic)
    raw = llm.ask(prompt)

    try:
        data = json.loads(raw)

        # Basic validation
        cleaned = []
        seen = set()

        for i, card in enumerate(data):
            front = card.get("front", "").strip()
            back = card.get("back", "").strip()

            # Skip empty or repeated
            if not front or front in seen:
                continue

            cleaned.append({"front": front, "back": back})
            seen.add(front)

            if len(cleaned) == n:
                break

        if len(cleaned) < n:
            raise ValueError

        return cleaned

    except:
        # SAFE fallback
        return [
            {"front": f"What is {topic}?", "back": f"Simple explanation of {topic}."}
            for _ in range(n)
        ]
