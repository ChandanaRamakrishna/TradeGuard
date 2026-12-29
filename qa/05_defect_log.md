# Defect Log

**No defects recorded yet.** Run the suite first. Log only what you actually observed; if nothing fails, say so in the summary and list the edge cases you tried.

## Format
```
DEF-001 | Severity: Medium | Status: Open
Title:
Steps:
Expected:
Actual:
Evidence: (screenshot in qa/selenium/artifacts/, or DB query)
Notes:
```

## Things worth probing (record the result either way)
| Probe | Related case | Result |
|---|---|---|
| Double-click Approve: one audit row or two? | TC-16 | |
| Click Approve, then Reject on the same pending item | TC-14/15 | |
| Ask about an instrument that is not in the book | TC-12 | |
| Empty question / only spaces / 5,000 characters | TC-13 | |
| Invalid or missing GROQ_API_KEY | TC-18 | |
| Refresh the page mid-approval: is the pending item lost or duplicated? | new | |
| Same question twice: duplicate audit rows? | new | |
| Question in lowercase / with a typo ("infosis") | new | |
| Injection text inside the question | TC-20 | |
| Dashboard figures after changing a limit in the CSV | TC-19 | |
