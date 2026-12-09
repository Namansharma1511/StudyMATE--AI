from datetime import date


def calculate_priority(difficulty: str, exam_date: str) -> float:
    """Higher score means a topic should generally be studied sooner."""
    difficulty_scores = {"Easy": 1, "Medium": 2, "Hard": 3}
    days_left = max((date.fromisoformat(exam_date) - date.today()).days, 0)
    urgency_score = 10 / max(days_left, 1)
    difficulty_score = difficulty_scores.get(difficulty, 2)
    return round((difficulty_score * 2) + urgency_score, 2)


def estimated_duration(difficulty: str) -> float:
    return {"Easy": 0.5, "Medium": 1.0, "Hard": 1.5}.get(difficulty, 1.0)


def generate_plan(pending_tasks: list[dict], available_hours: float) -> list[dict]:
    """Prioritize pending tasks and fit them into today's available study time."""
    ranked = []
    for task in pending_tasks:
        item = dict(task)
        item["priority"] = calculate_priority(item["difficulty"], item["exam_date"])
        ranked.append(item)

    ranked.sort(key=lambda item: item["priority"], reverse=True)

    plan = []
    hours_left = float(available_hours)
    for task in ranked:
        if hours_left <= 0:
            break
        duration = estimated_duration(task["difficulty"])
        allocated = min(duration, hours_left)
        plan.append({
            "task_id": task["id"],
            "subject": task["subject"],
            "topic": task["topic"],
            "difficulty": task["difficulty"],
            "exam_date": task["exam_date"],
            "priority": task["priority"],
            "hours": allocated,
        })
        hours_left = round(hours_left - allocated, 2)

    return plan
