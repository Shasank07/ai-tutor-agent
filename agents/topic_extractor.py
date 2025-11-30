# agents/topic_extractor.py
import re
from typing import List
from agents.llm_wrapper import LLMWrapper

llm = LLMWrapper(backend="ollama")

def _heuristic_extract(question: str):
    # simple heuristics: keywords mapping
    q = question.lower()
    mapping = {
        "friction": ["friction","slip","slide","rough","polythene","brake"],
        "force_pressure": ["pressure","force","newton","suction","knife","area","pressure"],
        "sound": ["sound","vibrate","vibration","pitch","loudness","frequency","bell"]
    }
    for k,v in mapping.items():
        for token in v:
            if token in q:
                return [k]
    return []

def extract_subtopics(question: str, top_k: int = 1) -> List[str]:
    h = _heuristic_extract(question)
    if h:
        return h[:top_k]
    # fallback LLM
    prompt = f"Extract 1 short subtopic tag for this question:\nQUESTION: {question}\nReturn JSON array like [\"subtopic\"]"
    try:
        out = llm.generate_json(prompt, max_tokens=128)
        if isinstance(out, list):
            return [re.sub(r"\s+","_",t.strip().lower()) for t in out[:top_k]]
    except Exception:
        pass
    # default
    return ["general"]
