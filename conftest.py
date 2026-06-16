import pytest
from playwright.sync_api import sync_playwright
import os

@pytest.fixture(scope="session")
def browser():
    playwright = sync_playwright().start()
    headless = os.getenv("HEADLESS", "false").lower() == "true"
    browser = playwright.chromium.launch(headless=headless)
    yield browser
    browser.close()
    playwright.stop()

@pytest.fixture
def page(browser):
    page = browser.new_page()
    yield page
    page.close()