import streamlit as st
from datetime import date, timedelta
from database import (
    init_db, add_subject, list_subjects, list_tasks, update_task_status,
    delete_subject, get_progress, get_all_tasks
)
from planner import generate_plan, calculate_priority

st.set_page_config(
    page_title="StudyMate AI",
    page_icon="📚",
    layout="wide",
)

init_db()

st.markdown("""
<style>
    .main-title {font-size: 2.4rem; font-weight: 800; margin-bottom: 0;}
    .subtitle {color: #64748b; margin-top: .25rem;}
    div[data-testid="stMetric"] {background: rgba(120,120,120,.06); padding: 14px; border-radius: 12px;}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("📚 StudyMate AI")
    st.caption("Your personal study planning agent")
    page = st.radio(
        "Navigate",
        ["Dashboard", "Add Subjects", "Study Plan", "Progress Tracker", "About"]
    )
    st.divider()
    st.caption("Data is saved locally in a SQLite database.")

subjects = list_subjects()
tasks = list_tasks()
completed, total = get_progress()

if page == "Dashboard":
    st.markdown('<p class="main-title">StudyMate AI</p>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Plan smarter. Study consistently. Track your progress.</p>', unsafe_allow_html=True)
    st.write("")
    c1, c2, c3 = st.columns(3)
    c1.metric("Subjects", len(subjects))
    c2.metric("Study topics", total)
    c3.metric("Completed topics", completed)

    if total:
        st.progress(completed / total, text=f"{completed} of {total} topics completed")
    else:
        st.info("Start by adding a subject and its topics from the Add Subjects page.")

    st.subheader("Upcoming exams")
    upcoming = sorted(
        [s for s in subjects if s["exam_date"] >= date.today().isoformat()],
        key=lambda s: s["exam_date"]
    )
    if not upcoming:
        st.write("No upcoming exams added yet.")
    else:
        for s in upcoming[:5]:
            days_left = (date.fromisoformat(s["exam_date"]) - date.today()).days
            st.write(f"**{s['name']}** — {s['exam_date']} · {days_left} day(s) left · {s['difficulty']}")

    st.subheader("How the agent works")
    a, b, c = st.columns(3)
    a.markdown("**1. Understand**\n\nCollect subjects, topics, deadlines, difficulty and available time.")
    b.markdown("**2. Prioritize**\n\nRank pending topics using deadline urgency and difficulty.")
    c.markdown("**3. Replan**\n\nGenerate a fresh plan whenever your available hours or task status changes.")

elif page == "Add Subjects":
    st.title("Add Subjects")
    st.write("Enter a subject, comma-separated topics, difficulty and exam date.")
    with st.form("add_subject_form", clear_on_submit=True):
        name = st.text_input("Subject name", placeholder="e.g. Data Structures")
        topics_text = st.text_area("Topics", placeholder="Arrays, Linked Lists, Stacks")
        difficulty = st.select_slider("Difficulty", options=["Easy", "Medium", "Hard"], value="Medium")
        exam_date = st.date_input("Exam date", value=date.today() + timedelta(days=7), min_value=date.today())
        submitted = st.form_submit_button("Save Subject", type="primary")
        if submitted:
            topics = [t.strip() for t in topics_text.split(",") if t.strip()]
            if not name.strip():
                st.error("Please enter a subject name.")
            elif not topics:
                st.error("Please enter at least one topic, separated by commas.")
            else:
                add_subject(name.strip(), topics, difficulty, exam_date.isoformat())
                st.success(f"Saved {name.strip()} with {len(topics)} topic(s).")
                st.rerun()

    st.subheader("Your subjects")
    subjects = list_subjects()
    if not subjects:
        st.info("No subjects yet.")
    else:
        for s in subjects:
            with st.container(border=True):
                left, right = st.columns([4, 1])
                left.markdown(f"**{s['name']}**")
                left.caption(f"{s['difficulty']} · Exam: {s['exam_date']} · Topics: {s['topic_count']}")
                if right.button("Delete", key=f"delete_{s['id']}"):
                    delete_subject(s["id"])
                    st.rerun()

elif page == "Study Plan":
    st.title("Today's Smart Study Plan")
    st.write("The planner ranks pending topics by urgency and difficulty, then fits them into your available time.")
    daily_hours = st.slider("Available study time today (hours)", min_value=0.5, max_value=12.0, value=3.0, step=0.5)
    if st.button("Generate / Replan My Day", type="primary"):
        pending = [t for t in list_tasks() if not t["completed"]]
        plan = generate_plan(pending, daily_hours)
        st.session_state["current_plan"] = plan
        st.session_state["plan_hours"] = daily_hours

    if "current_plan" in st.session_state:
        plan = st.session_state["current_plan"]
        if not plan:
            st.success("No pending topics found. Add subjects or enjoy your free time!")
        else:
            total_hours = sum(item["hours"] for item in plan)
            st.metric("Planned time", f"{total_hours:.1f} hours")
            for i, item in enumerate(plan, start=1):
                with st.container(border=True):
                    col1, col2 = st.columns([4, 1])
                    col1.markdown(f"**{i}. {item['subject']} — {item['topic']}**")
                    col1.caption(f"Exam: {item['exam_date']} · Difficulty: {item['difficulty']} · Priority score: {item['priority']}")
                    col2.metric("Time", f"{item['hours']:.1f} h")
            st.caption("To replan, change the available hours or mark a topic complete in Progress Tracker, then generate the plan again.")
    else:
        st.info("Choose your available hours and click Generate / Replan My Day.")

elif page == "Progress Tracker":
    st.title("Progress Tracker")
    completed, total = get_progress()
    st.metric("Completion", f"{completed}/{total}", delta=f"{round(completed / total * 100) if total else 0}%")
    if total:
        st.progress(completed / total, text="Overall topic completion")
        st.write("Check a topic when you finish it. Your progress is saved locally.")
        for task in list_tasks():
            label = f"{task['subject']} — {task['topic']}"
            new_status = st.checkbox(label, value=bool(task["completed"]), key=f"done_{task['id']}")
            if new_status != bool(task["completed"]):
                update_task_status(task["id"], new_status)
                st.rerun()
    else:
        st.info("Add subjects and topics to start tracking your progress.")

elif page == "About":
    st.title("About StudyMate AI")
    st.write("""
    StudyMate AI is a student-focused study planning prototype.

    **Core workflow**
    1. Collect subjects, topics, exam dates, difficulty and available study time.
    2. Score pending topics based on deadline urgency and difficulty.
    3. Generate a practical daily plan within the available time.
    4. Track completed and pending topics.
    5. Re-plan whenever the student changes available time or task status.

    **Current implementation:** deterministic planning logic with local SQLite persistence.
    It does not call an external large language model by default. This makes the prototype usable without an API key or internet connection after installation.
    """)
    st.subheader("Demo tips")
    st.write("- Add at least two subjects with different exam dates and difficulty levels.")
    st.write("- Generate a plan with 2–3 available hours.")
    st.write("- Mark one topic completed, then regenerate the plan to show replanning.")
