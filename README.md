# ConstraintX AI

ConstraintX AI is a general-purpose, interactive Constraint Satisfaction Problem (CSP) solver. It demonstrates **Backtracking Search** with **Forward Checking**, plus optional MRV, Degree, and Least Constraining Value (LCV) heuristics.

## Included demos
- **Map Coloring:** neighboring regions must use different colors.
- **N-Queens:** no two queens share a row or diagonal.
- **Exam Scheduling:** illustrative conflict graph; conflicting exams cannot share a time slot.

> The exam-conflict graph is generated as a teaching example. Replace it with actual student-enrollment data before using this for a real college timetable.

## Run on Replit or a computer
1. Create a Python Repl / project.
2. Upload or extract this project folder into it.
3. Install dependencies from `requirements.txt` (Replit may do this automatically).
4. Run `streamlit run app.py`.
5. Open the web preview.

If Replit's interface does not offer ZIP import on your device, extract the ZIP using your phone's file manager and upload the files/folders, or use Replit's upload option where available.

## Run locally
```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Run tests
```bash
python -m unittest discover -s tests
```

## How Forward Checking works
After assigning a value to a variable, the solver examines each unassigned neighbor and removes values that violate the binary constraint. If any neighbor's domain becomes empty, the current branch is abandoned and the solver backtracks. Each recursive branch receives its own copied domains, so failed branches do not corrupt other branches.

## Project structure
```text
ConstraintX-AI/
├── app.py
├── csp_engine/
│   ├── __init__.py
│   └── solver.py
├── problems/
│   ├── __init__.py
│   └── templates.py
├── tests/
│   └── test_solver.py
└── requirements.txt
```

## Current limitations
- Constraints are binary (between pairs of variables).
- The chat-like experience is currently a guided interface, not a free-form LLM assistant.
- Exam data is synthetic; no real student, room-capacity, invigilator, or equipment constraints are loaded yet.
- Visualization is currently a readable execution trace and N-Queens board; graph/timeline visualizations are planned extensions.
