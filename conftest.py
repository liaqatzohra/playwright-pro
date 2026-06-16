import pytest
from playwright.sync_api import sync_playwright
import os

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as playwright:
        # headless=True on CI, False locally for debugging
        headless = os.environ.get("CI", "false") == "true"
        browser = playwright.chromium.launch(headless=headless)
        yield browser
        browser.close()
    playwright.stop()

@pytest.fixture
def page(browser):
    page = browser.new_page()
    yield page
    page.close()