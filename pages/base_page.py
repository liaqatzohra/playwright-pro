from playwright.sync_api import Page
from utils.helpers import wait_for_element, is_element_visible, get_element_text


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    # pages/base_page.py
    def navigate(self, url: str):
        self.page.goto(url)
        self.page.wait_for_load_state("domcontentloaded")  # ✅ faster & reliable

    def click(self, selector: str) -> None:
        self.page.click(selector)

    def fill(self, selector: str, text: str) -> None:
        self.page.fill(selector, text)

    def is_visible(self, selector: str) -> bool:
        return is_element_visible(self.page, selector)

    def wait_for(self, selector: str, timeout: int = 5000) -> bool:
        return wait_for_element(self.page, selector, timeout)

    def get_text(self, selector: str) -> str:
        return get_element_text(self.page, selector)

    def wait(self, ms: int) -> None:
        self.page.wait_for_timeout(ms)

    def screenshot(self, name: str) -> None:
        import os
        os.makedirs("reports/screenshots", exist_ok=True)
        self.page.screenshot(path=f"reports/screenshots/{name}.png")

    @property
    def url(self) -> str:
        return self.page.url

    @property
    def title(self) -> str:
        return self.page.title()