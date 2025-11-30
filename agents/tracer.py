# agents/tracer.py
import json
from pathlib import Path
from typing import Dict

PROFILES_DIR = Path("data/profiles")
PROFILES_DIR.mkdir(parents=True, exist_ok=True)

def load_profile(student_id: str) -> Dict:
    p = PROFILES_DIR / f"{student_id}.json"
    if not p.exists():
        profile = {"student_id": student_id, "proficiency": {}, "history": []}
        save_profile(student_id, profile)
        return profile
    return json.loads(p.read_text())

def save_profile(student_id: str, profile: Dict):
    p = PROFILES_DIR / f"{student_id}.json"
    p.write_text(json.dumps(profile, indent=2))

def update_proficiency(profile: Dict, topic: str, correct: bool) -> float:
    prof = profile.setdefault("proficiency", {})
    cur = prof.get(topic, 0.2)  # start low
    # simple Bayesian-ish update
    if correct:
        new = cur + (1 - cur) * 0.35
    else:
        new = cur * 0.7
    prof[topic] = round(new, 6)
    # append history
    profile.setdefault("history", []).append({"topic": topic, "correct": bool(correct)})
    return prof[topic]
