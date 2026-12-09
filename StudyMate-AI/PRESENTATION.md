# StudyMate AI — Hackathon Demo Script

## 60–90 second opening
"Hello everyone. Our project is StudyMate AI, a personal study planning agent for college students. Students often have multiple subjects, different exam dates, and limited study time. StudyMate AI helps organize their workload, prioritize topics, create a daily plan, and track progress."

## Live demo (2–3 minutes)
1. **Dashboard:** Show subject count, topic count, completed topics, and upcoming exams.
2. **Add Subjects:** Add two subjects with different deadlines and difficulty.
   - Data Structures — Arrays, Linked Lists, Stacks — Hard — exam in 5 days.
   - Python — Variables, Loops, Functions — Medium — exam in 10 days.
3. **Study Plan:** Set available time to 3 hours and click Generate / Replan My Day. Explain that the app scores pending topics using difficulty and deadline urgency, then fits tasks into available time.
4. **Progress Tracker:** Mark one topic complete. Return to the planner and regenerate the plan to show the completed topic is no longer scheduled.
5. **Persistence:** Refresh the browser and show that subjects and completion status remain saved.

## Explain the agent workflow
- **Input:** subjects, topics, difficulty, exam date, available hours.
- **Decision:** calculate a priority score for each pending topic.
- **Action:** allocate study time to the highest-priority topics first.
- **Feedback:** use task completion status and changed available hours to create a revised plan.

## Honest technical note
"The current prototype uses a deterministic planning engine and SQLite storage, so it works without an API key. It demonstrates the plan–monitor–replan workflow. A language-model integration is a possible next step, but is not connected in this version."

## Questions judges may ask
**Q: Is this using a large language model?**  
A: "Not in this version. The current planning logic is rule-based and explainable. We kept the prototype self-contained and reliable; an LLM integration can be added as a separate module."

**Q: How is priority calculated?**  
A: "The priority score combines difficulty and deadline urgency. Harder subjects get a higher difficulty score, and topics with closer exam dates get a higher urgency score."

**Q: What happens when a student falls behind?**  
A: "The student updates completion status or available hours, then generates a new plan. Completed tasks are excluded from the next plan."

**Q: Where is data saved?**  
A: "Subjects and tasks are stored in a local SQLite database in the project folder."

## Suggested next improvements
- Add a conversational natural-language interface
- Add a multi-day timetable and calendar export
- Add optional LLM integration with an API key
- Add automated tests and stronger scheduling constraints
