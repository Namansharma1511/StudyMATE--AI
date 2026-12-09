# StudyMate AI — Personal Study Planning Agent

A beginner-friendly Streamlit prototype for managing subjects, prioritizing study topics, generating a daily plan, and tracking progress.

## Features
- Add multiple subjects with comma-separated topics
- Store difficulty and exam date
- Prioritize topics by deadline urgency and difficulty
- Generate a daily plan based on available hours
- Track completed and pending topics
- Save subjects and progress in a local SQLite database
- Re-plan by changing available study time or completion status

## Requirements
- Python 3.10 or newer
- Internet connection for the initial package installation

## Run on Windows (VS Code)
1. Extract the ZIP file.
2. Open the extracted `StudyMate-AI` folder in VS Code.
3. Open Terminal → New Terminal.
4. (Optional but recommended) Create a virtual environment:
   ```powershell
   python -m venv .venv
   ```
5. Activate it:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
   If PowerShell blocks activation, you can skip activation and use the Python installation where Streamlit is installed, or run:
   ```powershell
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   .\.venv\Scripts\python.exe -m streamlit run app.py
   ```
6. Install dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   ```
7. Start the app:
   ```powershell
   python -m streamlit run app.py
   ```
8. Open the `Local URL` shown in the terminal, usually http://localhost:8501.

## Demo flow
1. Open **Add Subjects**.
2. Add `Data Structures`, topics `Arrays, Linked Lists, Stacks`, difficulty `Hard`, exam date 5 days from today.
3. Add `Python`, topics `Variables, Loops, Functions`, difficulty `Medium`, exam date 10 days from today.
4. Open **Study Plan**, choose 3 hours and click **Generate / Replan My Day**.
5. Open **Progress Tracker** and mark one topic complete.
6. Return to **Study Plan** and generate again to show the plan adjusts to pending topics.
7. Refresh or restart the app and show that the subject/task data remains in the local database.

## Important scope note
This version uses a transparent rule-based planning engine; it does not call an external LLM by default. Do not claim that a third-party AI model is connected. The agent-like workflow is: collect requirements → prioritize pending work → allocate study time → monitor progress → re-plan. An LLM/API integration can be added later if required and if an API key is available.

## Project structure
- `app.py` — Streamlit interface
- `planner.py` — priority scoring and schedule generation
- `database.py` — SQLite persistence
- `requirements.txt` — Python dependency
- `PRESENTATION.md` — short demo/presentation script
