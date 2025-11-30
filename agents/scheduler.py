# agents/scheduler.py
import math
from datetime import datetime, timedelta
import json
from pathlib import Path

SCHED_DIR = Path("data/srs")
SCHED_DIR.mkdir(parents=True, exist_ok=True)

def state_path(student_id, card_id):
    return SCHED_DIR / f"{student_id}__{card_id}.json"

def sm2_update(state: dict, quality: int):
    reps = state.get("reps", 0)
    interval = state.get("interval", 0)
    ef = state.get("ef", 2.5)
    if quality < 3:
        reps = 0
        interval = 1
    else:
        reps += 1
        if reps == 1:
            interval = 1
        elif reps == 2:
            interval = 6
        else:
            interval = math.ceil(interval * ef)
        ef = ef + (0.1 - (5-quality)*(0.08 + (5-quality)*0.02))
        if ef < 1.3:
            ef = 1.3
    next_review = (datetime.utcnow() + timedelta(days=interval)).isoformat()
    return {"reps": reps, "interval": interval, "ef": ef, "next_review": next_review}

def save_state(student_id, card_id, state):
    state_path(student_id, card_id).write_text(json.dumps(state))

def load_state(student_id, card_id):
    p = state_path(student_id, card_id)
    if p.exists():
        return json.loads(p.read_text())
    st = {"reps":0,"interval":0,"ef":2.5,"next_review": None}
    save_state(student_id, card_id, st)
    return st
