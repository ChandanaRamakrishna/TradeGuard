# Test Summary Report

| Field | Value |
|---|---|
| Build / commit | Local working tree; commit not recorded |
| Date | 2026-12-29 |
| Environment | Windows 11, Python 3.12.3, pytest 9.2.0, Chrome headless, local Streamlit, Groq |

## Results

| Total cases | Automated cases mapped | Executed | Passed | Failed after fixes | Manual not run |
|---|---:|---:|---:|---:|---:|
| 20 | 14 | 14 | 14 | 0 | 6 |

The deterministic Selenium group passed 11/11 in one run. The five LLM/approval tests passed across local runs; the unknown-instrument case passed after the deterministic guard fix. The full 16 pytest items were verified across marker groups and targeted reruns, not in one final combined run.

## Defects by severity

| Critical | High | Medium | Low |
|---:|---:|---:|---:|
| 0 open | 0 open (1 resolved) | 0 open | 0 open |

## Coverage notes

- Selenium validates metric values against `data/raw/trading_positions.csv`.
- VaR is checked by invariants because returns are simulated.
- Approval tests use a copied audit database at `database/audit-qa-copy.db`.
- LLM output can vary; the unknown-instrument flow now rejects unsupported instruments before invoking the LLM.
- Manual table inspection, invalid-key handling, and other manual-only cases remain unrun.

## Open risks

- GitHub Actions has not yet been confirmed on a completed GitHub run.
- The Postman collection has not been run in Postman.

## Verdict

Local automated Selenium cases passed after fixes. Review the manual cases and confirm GitHub Actions before treating the complete QA plan as finished.
