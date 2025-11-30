# notebooks/kaggle_starter.py
import requests, json
BASE = "http://localhost:8000"
student = "demo_student"
chapter = "force_and_pressure.txt"

# Pretest
resp = requests.post(f"{BASE}/pretest", json={"student_id": student, "chapter_file": chapter, "n_questions":5}).json()
quiz = resp['quiz']
quiz_id = resp['quiz_id']
print("Quiz ID:", quiz_id)
for q in quiz:
    print(q['id'], q['question'])
# Simulate all-correct answers for demo
answers = {q['id']: q['answer_index'] for q in quiz}
sub = requests.post(f"{BASE}/submit_answers", json={"student_id": student, "quiz_id": quiz_id, "answers": answers}).json()
print("Result:", sub)
report = requests.get(f"{BASE}/teacher_report/{student}").json()
print("Teacher Report:", json.dumps(report, indent=2))
