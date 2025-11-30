# Demo script - TutorAgent

## Start backend
(Assumes virtualenv active)
pip install -r requirements.txt
python -m services.orchestrator

## Generate pretest (curl)
curl -X POST "http://localhost:8000/pretest" -H "Content-Type: application/json" -d "{\"student_id\":\"S1\",\"chapter_file\":\"data/chapters/force_and_pressure.txt\",\"n_questions\":5}"

## Submit answers
curl -X POST "http://localhost:8000/submit_answers" -H "Content-Type: application/json" -d "{\"student_id\":\"S1\",\"quiz_id\":\"<QUIZ_ID>\",\"answers\":{\"Q1\":\"A\",\"Q2\":\"B\"}}"

## Teacher summary
curl "http://localhost:8000/teacher_summary/S1"

## Explain / flashcards / remedial quiz
curl -X POST "http://localhost:8000/explain" -H "Content-Type: application/json" -d "{\"topic\":\"friction\",\"student_level\":\"class_8\"}"
curl -X POST "http://localhost:8000/flashcards" -H "Content-Type: application/json" -d "{\"topic\":\"friction\",\"n\":3}"
curl -X POST "http://localhost:8000/remedial_quiz" -H "Content-Type: application/json" -d "{\"topic\":\"friction\",\"n\":3}"
