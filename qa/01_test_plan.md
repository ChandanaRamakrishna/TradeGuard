# TradeGuard — Test Plan

**Product:** TradeGuard, a prototype AI trading-risk and limit monitoring system (Streamlit UI, LangGraph agent, MCP tools, RAG policy retrieval, human approval, SQLite audit log).
**Data:** 7 synthetic positions and a fictional policy. Not a production risk system.

## 1. Scope
**In scope:** dashboard metrics, limit-breach display, the Investigate flow (tool selection, grounded explanation), approval/reject flow, audit log, handling of bad input and a failing LLM dependency.
**Out of scope:** load/performance testing, real market data, security hardening beyond prompt-injection checks, cloud deployment.

## 2. Features under test
| Area | What is verified |
|---|---|
| Dashboard | Exposure, Critical/Warning counts and VaR shown match an independent recomputation from the CSV |
| Breach detection | Infosys is Critical at 120% of limit; thresholds Normal <90%, Warning 90-100%, Critical >100% |
| Investigate agent | Correct tools selected; every figure in the answer traces to tool output; policy cited |
| Human-in-the-loop | Nothing is recorded without a human approve/reject; double click is idempotent |
| Audit log | One row per decision; UI matches the database |
| Resilience | Empty input, unknown instrument, invalid LLM key, prompt injection |

## 3. Test types
Functional (UI), data-integrity (UI vs CSV/DB oracle), negative, security (prompt injection), regression (re-run after changing a limit or threshold), API-dependency (Postman against the Groq API).

## 4. Approach and tools
Selenium + pytest for UI automation; an oracle in `helpers.py` recomputes expected values from the CSV so tests never trust the app's own code; Postman for the LLM provider API; GitHub Actions runs the non-LLM tests on every push. LLM-dependent tests are marked `llm` because wording varies between runs, so they assert on facts (status, tools, numbers) and not on phrasing.

## 5. Environment
Chrome (headless), Python 3.11+, Streamlit app on `localhost:8501`, a **copy** of the audit DB for tests that write to it, `GROQ_API_KEY` for `llm` tests.

## 6. Entry criteria
App starts without errors; CSV and policy file present; audit DB copy available; API key set for LLM tests.

## 7. Exit criteria
All High-priority cases executed; no open Critical/High defects; pass rate and defect counts recorded in the summary report.

## 8. Risks
| Risk | Mitigation |
|---|---|
| LLM output wording is non-deterministic | Assert on facts, not phrasing; retry once before logging a defect |
| `st.dataframe` renders on a canvas, so cell values are not readable by Selenium | Test metrics and markdown/JSON output; verify tables manually or switch one table to `st.table` (logged as a testability finding) |
| Tests that approve/reject mutate the audit DB | Run against a DB copy; assert on row-count deltas |
| VaR uses simulated returns | Check invariants (positive, below exposure) unless an expected value is configured |
