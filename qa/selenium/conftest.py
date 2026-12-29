from pathlib import Path
import pytest
from selenium import webdriver
import config, helpers

ART = Path(__file__).parent / "artifacts"
ART.mkdir(exist_ok=True)


@pytest.fixture
def driver():
    opts = webdriver.ChromeOptions()
    if config.HEADLESS:
        opts.add_argument("--headless=new")
    opts.add_argument("--window-size=1600,1000")
    opts.add_argument("--no-sandbox")
    d = webdriver.Chrome(options=opts)          # Selenium Manager fetches the driver
    d.get(config.APP_URL)
    helpers.wait_ready(d)
    yield d
    d.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    rep = (yield).get_result()
    if rep.when == "call" and rep.failed and "driver" in item.funcargs:
        item.funcargs["driver"].save_screenshot(str(ART / f"{item.name}.png"))
