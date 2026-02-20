# conftest.py
import os
import pytest
import allure
from datetime import datetime
from playwright.sync_api import sync_playwright

BASE_URL = "https://www.automationexercise.com"

@pytest.fixture(scope="session")
def base_url():
    return BASE_URL

@pytest.fixture(scope="session")
def pw():
    with sync_playwright() as p:
        yield p

@pytest.fixture(scope="session")
def browser(pw):
    browser = pw.chromium.launch(headless=False)  # headless=True qilsa ham bo'ladi
    yield browser
    browser.close()

@pytest.fixture()
def context(browser):
    context = browser.new_context(
        viewport={"width": 1366, "height": 768}
    )
    yield context
    context.close()

@pytest.fixture()
def page(context):
    page = context.new_page()
    page.set_default_timeout(15000)
    yield page
    page.close()

def _safe_mkdir(path: str):
    os.makedirs(path, exist_ok=True)

@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    """
    Test FAIL bo'lsa:
    - screenshot
    - html source
    - current url
    Allure'ga attach qiladi.
    """
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page", None)
        if page is None:
            return

        now = datetime.now().strftime("%Y%m%d_%H%M%S")
        artifacts_dir = os.path.join(os.getcwd(), "artifacts")
        _safe_mkdir(artifacts_dir)

        # URL attach
        try:
            allure.attach(
                page.url,
                name="failed_url",
                attachment_type=allure.attachment_type.TEXT
            )
        except Exception:
            pass

        # Screenshot attach
        try:
            screenshot_path = os.path.join(artifacts_dir, f"{item.name}_{now}.png")
            page.screenshot(path=screenshot_path, full_page=True)
            with open(screenshot_path, "rb") as f:
                allure.attach(
                    f.read(),
                    name="screenshot",
                    attachment_type=allure.attachment_type.PNG
                )
        except Exception:
            pass

        # Page source attach
        try:
            html_path = os.path.join(artifacts_dir, f"{item.name}_{now}.html")
            html = page.content()
            with open(html_path, "w", encoding="utf-8") as f:
                f.write(html)
            allure.attach(
                html,
                name="page_source",
                attachment_type=allure.attachment_type.HTML
            )
        except Exception:
            pass