# TradeGuard QA suite

This folder contains the test plan, test cases, defect log, run summary, Selenium UI tests, and Postman requests.

## Local Selenium tests

Install the QA requirements from the repository root:

```powershell
python -m pip install -r qa/selenium/requirements-qa.txt
```

Start the app in Terminal 1 from the repository root:

```powershell
streamlit run dashboard/app.py
```

In Terminal 2, also from the repository root, run the deterministic tests:

```powershell
python -m pytest qa/selenium -m "not llm and not approval" -v
```

These tests expect the app at `http://localhost:8501`. The test oracle uses `data/raw/trading_positions.csv` by default.

## LLM and approval tests

These tests call Groq and write approval decisions. Use a copy of the audit database. Run this once from the repository root:

```powershell
Copy-Item .\database\audit.db .\database\audit-qa-copy.db
```

Set the same variables in both terminals before starting the app in Terminal 1 and running pytest in Terminal 2:

```powershell
$env:TRADEGUARD_DB = (Resolve-Path .\database\audit-qa-copy.db).Path
$env:TRADEGUARD_AUDIT_TABLE = "decisions"
$env:GROQ_API_KEY = "your-key"
```

Restart the app after setting its variables. In Terminal 2, run:

```powershell
python -m pytest qa/selenium -m "llm or approval" -v
```

The Groq key is read from the environment and must not be committed. The app writes to `database/audit-qa-copy.db` when that path is set.

## Local verification

- The 11 deterministic Selenium tests passed together.
- The 5 LLM/approval tests passed across local runs. The unknown-instrument test exposed a Tesla hallucination; a deterministic guard was added and the targeted test passed afterward.
- The Postman collection and GitHub Actions workflow have not been verified by a completed Postman run or GitHub Actions run.

See [the test plan](01_test_plan.md), [test cases](02_test_cases.md), [defect log](05_defect_log.md), and [summary report](06_test_summary_report.md) for details.
