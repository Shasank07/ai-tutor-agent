import json
from agents.llm_client import LLM

llm = LLM()

EXPLAIN_PROMPT = """
Explain the topic "{TOPIC}" to a Class 8 student.

RETURN JSON ONLY:
{
  "topic": "...",
  "micro_lesson": [
      "Key idea 1",
      "Key idea 2",
      "Key idea 3"
  ],
  "summary": "short summary here"
}
"""

def explain_topic(topic: str):
    raw = llm.ask(EXPLAIN_PROMPT.format(TOPIC=topic))
    try:
        return json.loads(raw)
    except:
        return {
            "topic": topic,
            "micro_lesson": [
                f"What is {topic}?",
                f"Why {topic} is important?",
                f"Examples of {topic}"
            ],
            "summary": f"{topic} explained simply."
        }
