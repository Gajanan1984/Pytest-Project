import os
import datetime
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options


# Report locations
REPORT_DIR = os.environ.get("REPORT_DIR", os.path.join(os.path.dirname(os.path.dirname(__file__)), "reports"))
SCREENSHOT_DIR = os.path.join(REPORT_DIR, "screenshots")


@pytest.fixture(scope="function")
def driver(request):
    options = Options()
    # show browser by default (headed). Allow HEADLESS env var to run headless.
    headless = os.environ.get("HEADLESS", "0") == "1"
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    # attach driver to the test item so hooks can access it
    try:
        request.node._driver = driver
    except Exception:
        pass
    try:
        yield driver
    finally:
        try:
            driver.quit()
        except Exception:
            pass


def pytest_sessionstart(session):
    # ensure report directories exist before any tests run
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)
    os.makedirs(REPORT_DIR, exist_ok=True)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # execute all other hooks to obtain the report object
    outcome = yield
    rep = outcome.get_result()
    # we only want to take screenshot on test call failures
    if rep.when == "call" and rep.failed:
        driver = getattr(item, "_driver", None)
        if driver:
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            name = f"{item.name}_{timestamp}.png"
            path = os.path.join(SCREENSHOT_DIR, name)
            try:
                driver.save_screenshot(path)
                # append screenshot path to longrepr so it's visible in reports
                try:
                    if hasattr(rep, "longrepr") and isinstance(rep.longrepr, str):
                        rep.longrepr = rep.longrepr + f"\nScreenshot: {path}"
                except Exception:
                    pass
            except Exception:
                # don't let screenshot failure break the test reporting
                pass
