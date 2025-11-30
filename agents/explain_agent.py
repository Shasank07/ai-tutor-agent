from agents.llm_wrapper import LLM
import json

llm = LLM()

PROMPT = """
You are an AI tutor for class 8 students.

Explain the topic "{TOPIC}" in SIMPLE language.

Return STRICT JSON ONLY. No extra text. No comments.

JSON FORMAT (escape braces intentionally):
{{
  "topic": "{TOPIC}",
  "micro_lesson": [
    "Clear point 1",
    "Clear point 2",
    "Clear point 3"
  ],
  "short_summary": "1–2 line summary"
}}
"""

def explain_topic(topic):
    prompt = PROMPT.format(TOPIC=topic)
    raw = llm.ask(prompt)

    try:
        return json.loads(raw)
    except:
        return {
            "topic": topic,
            "micro_lesson": [
                "Basic explanation point 1",
                "Basic explanation point 2",
                "Basic explanation point 3",
            ],
            "short_summary": "Short explanation summary."
        }
