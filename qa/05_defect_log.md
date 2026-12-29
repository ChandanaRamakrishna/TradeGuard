# Defect Log

## DEF-001 — Unknown instrument received a fabricated critical alert

- **Severity:** High
- **Status:** Resolved
- **Observed:** Asking why Tesla triggered an alert produced a critical Tesla explanation even though the only tool call was policy retrieval and Tesla was not in the portfolio.
- **Expected:** Unknown instruments are rejected before the LLM runs; no risk status is invented.
- **Fix:** Added a deterministic unknown-instrument check before tool planning. The targeted Selenium test passed after the fix.
- **Evidence:** `test_unknown_instrument_is_not_fabricated` passed after the guard was added and made case-insensitive.

No open defects are known from the automated cases executed so far. Manual-only cases remain unrun.
