# agents/teacher_agent.py
import json
from pathlib import Path

LOGS = Path("data/logs.json")
if not LOGS.exists():
    LOGS.write_text("[]")

def teacher_summary(student_id: str):
    logs = json.loads(LOGS.read_text(encoding="utf-8"))
    recent = [l for l in logs if l.get("student")==student_id]
    return {"student_id": student_id, "recent_activity": recent, "generated_at": __import__("datetime").datetime.utcnow().isoformat()}
