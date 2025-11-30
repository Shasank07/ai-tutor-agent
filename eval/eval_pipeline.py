# eval/eval_pipeline.py
import requests
import random
import csv
from pathlib import Path

BASE = "http://localhost:8000"
students = ["s1","s2","s3"]
chapter = "force_and_pressure.txt"  # ensure this exists in data/chapters

Path("eval/results").mkdir(parents=True, exist_ok=True)
rows = []
for s in students:
    pre = requests.post(f"{BASE}/pretest", json={"student_id": s, "chapter_file": chapter, "n_questions":5}).json()
    quiz = pre.get("quiz")
    quiz_id = pre.get("quiz_id")
    answers = {}
    for q in quiz:
        # simulate student: 60% chance to answer correctly initially
        if random.random() < 0.6:
            answers[q['id']] = q['answer_index']
        else:
            # choose wrong option
            choices = [0,1,2,3]
            choices.remove(q['answer_index'])
            answers[q['id']] = random.choice(choices)
    sub = requests.post(f"{BASE}/submit_answers", json={"student_id": s, "quiz_id": quiz_id, "answers": answers}).json()
    rows.append({"student": s, "score": sub.get("score"), "total": sub.get("total")})
# write CSV
with open("eval/results/summary.csv","w",newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["student","score","total"])
    writer.writeheader()
    for r in rows:
        writer.writerow(r)
print("Done. See eval/results/summary.csv")
