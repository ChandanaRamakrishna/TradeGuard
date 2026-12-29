"""All app-specific settings live here. Adjust once, tests follow."""
import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
APP_URL = os.getenv("TRADEGUARD_URL", "http://localhost:8501")
_DEFAULT_POSITIONS_CSV = PROJECT_ROOT / "data" / "raw" / "trading_positions.csv"
_POSITIONS_CSV_OVERRIDE = os.getenv("TRADEGUARD_POSITIONS_CSV")
POSITIONS_CSV = Path(_POSITIONS_CSV_OVERRIDE) if _POSITIONS_CSV_OVERRIDE else _DEFAULT_POSITIONS_CSV
if not POSITIONS_CSV.is_file():
    POSITIONS_CSV = _DEFAULT_POSITIONS_CSV
AUDIT_DB = Path(os.getenv("TRADEGUARD_DB", str(PROJECT_ROOT / "database" / "audit.db")))
AUDIT_TABLE = os.getenv("TRADEGUARD_AUDIT_TABLE", "decisions")
HEADLESS = os.getenv("HEADED") != "1"
LLM_TIMEOUT = int(os.getenv("LLM_TIMEOUT", "90"))

# Policy thresholds (your policy: Normal <90, Warning 90-100 inclusive, Critical >100)
WARNING_PCT, CRITICAL_PCT = 90.0, 100.0

# UI labels, taken from the dashboard screenshots
TABS = ["Portfolio", "Risk alerts", "Investigate", "Approval", "Audit log"]
METRICS = {"exposure": "Portfolio exposure", "var": "95% one-day VaR",
           "critical": "Critical positions", "warning": "Warning positions"}
QUESTION_LABEL = "Ask a risk question"
RUN_BUTTON = "Run investigation"
APPROVE_BUTTON, REJECT_BUTTON = "Approve", "Reject"      # TODO: confirm exact labels
RESULT_MARKER = "selected_tools"       # key visible in the st.json output after a run
INFOSYS_TOOLS = ["lookup_position", "check_limit_breaches", "retrieve_policy"]
