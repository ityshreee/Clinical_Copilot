# Isolated Context Clinical Copilot
Academic prototype. **Synthetic data only. Not for clinical use.**

Stack: HTML/JS, FastAPI, MySQL, Ollama (`llama3.2:3b`, `nomic-embed-text`).

## Setup (VS Code)
Install first: Python 3.10+, MySQL Server 8 (note the root password), Ollama.
Open the `copilot` folder in VS Code, then Terminal > New Terminal.

Windows:

    python -m venv .venv
    .venv\Scripts\python -m pip install -r requirements.txt
    ollama pull llama3.2:3b
    ollama pull nomic-embed-text
    .venv\Scripts\python setup_db.py
    .venv\Scripts\python check.py

Mac/Linux: use `python3 -m venv .venv`, then `.venv/bin/python` in place of `.venv\Scripts\python`.

Continue only when every check says PASS. Then:

    .venv\Scripts\python test_app.py
    .venv\Scripts\python evaluate.py
    .venv\Scripts\python -m uvicorn app:app --host 127.0.0.1

Open http://127.0.0.1:8000. Logins are shown by setup_db.py and saved in `.env`.
Never share `.env`.

## What each test proves
- check.py: MySQL and both real models respond. Not answer quality.
- test_app.py: app logic with real MySQL (`copilot_test`) and FAKE models.
- evaluate.py: real model selection on 10 starter questions. Does not score written answers.

## Flow
Login and access check > one patient's rows (SQL filter) > embeddings saved in MySQL,
similarity computed in Python, top 5 > LLM picks IDs > IDs validated > original text.
Optional, off by default: AI-written statements with citations (membership checked, not truth).
Drug warnings are fixed demo rules, not AI.

## Upload format
    [{"id":"N1","patientId":"SYN-001","type":"note","text":"Synthetic note."}]
medication and allergy records also need "drug".

## Limits
AI can miss or misselect records and written answers can be false. No relevance cutoff.
Drug rules are few and not clinically validated; all medications count as active; no record dates.
No HTTPS, configured database encryption, user management or FHIR. Audit is not tamper-proof
(the app user can only insert into it; a MySQL admin can change it).
