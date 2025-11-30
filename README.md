# TutorAgent — An Agentic AI Tutor for Class 8 Science

**Subtitle:** An agentic multi-agent tutor that generates short pretests, micro-lessons, flashcards and remedial quizzes from chapter text using local LLMs and lightweight agents.

## Overview
This project was built as a Capstone for the 5-Day AI Agents Intensive Course (Nov 10-14, 2025). TutorAgent demonstrates a compact multi-agent system: assessment, remediation, flashcards, and teacher summary — all orchestrated via a FastAPI backend and a lightweight React frontend.

## Demo
1. Start backend:
```bash
.venv\Scripts\activate
pip install -r requirements.txt
python -m services.orchestrator
