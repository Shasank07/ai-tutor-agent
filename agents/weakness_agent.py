# agents/weakness_agent.py
from typing import List, Dict
from agents.topic_extractor import extract_subtopics

def infer_question_topic(question_text: str) -> str:
    # Use heuristic extractor first
    tags = extract_subtopics(question_text, top_k=1)
    return tags[0] if tags else "general"

def detect_weak_topics(quiz_details: list, threshold: float = 0.6) -> Dict[str, float]:
    """
    quiz_details: list of dicts like {
       "id": "Q1", "question": "...", "correct_answer": "A", "user_answer": "B", "is_correct": False
    }
    Returns dict topic -> accuracy (0..1). Low accuracy means weak.
    """
    topic_stats = {}
    for d in quiz_details:
        qtext = d.get("question","")
        topic = infer_question_topic(qtext)
        rec = topic_stats.setdefault(topic, {"correct":0, "total":0})
        if d.get("is_correct"):
            rec["correct"] += 1
        rec["total"] += 1
    # compute accuracy
    topic_acc = {}
    for t, r in topic_stats.items():
        acc = r["correct"]/r["total"] if r["total"]>0 else 0.0
        topic_acc[t] = acc
    # return sorted by ascending accuracy
    return dict(sorted(topic_acc.items(), key=lambda kv: kv[1]))
