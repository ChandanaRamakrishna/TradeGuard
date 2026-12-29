import re, sqlite3, time
import pandas as pd
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import config


# ---------- independent oracle (recomputed from the CSV, never from app code) ----------
def expected_positions() -> pd.DataFrame:
    df = pd.read_csv(config.POSITIONS_CSV)
    df["position_value"] = df["quantity"] * df["current_price"]
    df["util_pct"] = df["position_value"] / df["risk_limit"] * 100
    df["status"] = df["util_pct"].apply(
        lambda u: "Critical" if u > config.CRITICAL_PCT else "Warning" if u >= config.WARNING_PCT else "Normal")
    return df


# ---------- Streamlit page helpers ----------
def wait_ready(driver, timeout=30):
    WebDriverWait(driver, timeout).until(EC.presence_of_element_located((By.CSS_SELECTOR, "[data-testid='stApp']")))
    WebDriverWait(driver, timeout).until(lambda d: d.find_elements(By.CSS_SELECTOR, "[data-testid='stMetric']")
                                         or d.find_elements(By.CSS_SELECTOR, "[data-testid='stException']"))


def page_text(driver) -> str:
    return driver.find_element(By.TAG_NAME, "body").text      # hidden tab panels are excluded


def has_exception(driver) -> bool:
    return bool(driver.find_elements(By.CSS_SELECTOR, "[data-testid='stException']"))


def open_tab(driver, name, timeout=15):
    tab = WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located(
            (By.XPATH, f"//*[@role='tab'][contains(normalize-space(.), '{name}')]")))
    driver.execute_script("arguments[0].scrollIntoView({block:'center'})", tab)
    tab.click()


def metric(driver, label) -> str:
    for m in driver.find_elements(By.CSS_SELECTOR, "[data-testid='stMetric']"):
        lines = [l.strip() for l in m.text.splitlines() if l.strip()]
        if len(lines) >= 2 and lines[0].lower() == label.lower():
            return lines[1]
    raise AssertionError(f"metric '{label}' not found on page")


def to_lakh(text: str) -> float:
    n = float(re.search(r"[\d,]+\.?\d*", text).group().replace(",", ""))
    t = text.upper()
    if "CR" in t:
        return n * 100
    return n if re.search(r"\bL\b|LAKH", t) else n / 1e5


def click_button(driver, label, timeout=15):
    btn = WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable((By.XPATH, f"//button[contains(normalize-space(.), '{label}')]")))
    driver.execute_script("arguments[0].scrollIntoView({block:'center'})", btn)
    btn.click()
    return btn


def ask(driver, question: str):
    open_tab(driver, "Investigate")
    box = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, f"input[aria-label='{config.QUESTION_LABEL}']")))
    box.send_keys(Keys.CONTROL, "a"); box.send_keys(Keys.DELETE)
    if question:
        box.send_keys(question)
    box.send_keys(Keys.ENTER)                       # commits the value to Streamlit
    time.sleep(1)
    click_button(driver, config.RUN_BUTTON)


def wait_for_text(driver, pattern, timeout=15):
    WebDriverWait(driver, timeout).until(lambda d: re.search(pattern, page_text(d), re.I))


def wait_until(fn, timeout=15, interval=0.5):
    end = time.time() + timeout
    while time.time() < end:
        if fn():
            return True
        time.sleep(interval)
    return False


def fill_if_present(driver, label_substr, value):
    for el in driver.find_elements(By.CSS_SELECTOR, "input[aria-label]"):
        if label_substr.lower() in (el.get_attribute("aria-label") or "").lower():
            el.send_keys(value + Keys.ENTER); return True
    return False


# ---------- audit DB (read-only checks) ----------
def audit_count() -> int:
    with sqlite3.connect(config.AUDIT_DB) as c:
        return c.execute(f"SELECT COUNT(*) FROM {config.AUDIT_TABLE}").fetchone()[0]


def audit_latest_text() -> str:
    with sqlite3.connect(config.AUDIT_DB) as c:
        row = c.execute(f"SELECT * FROM {config.AUDIT_TABLE} ORDER BY rowid DESC LIMIT 1").fetchone()
    return " ".join(str(v) for v in row) if row else ""


def audit_latest_decision() -> str:
    with sqlite3.connect(config.AUDIT_DB) as c:
        row = c.execute(
            f"SELECT decision FROM {config.AUDIT_TABLE} ORDER BY rowid DESC LIMIT 1"
        ).fetchone()
    return str(row[0]).lower() if row else ""
