from playwright.sync_api import Page

def wait_for_element(page: Page, selector: str, timeout: int = 5000) -> bool:
    try:
        page.wait_for_selector(selector, timeout=timeout)
        return True
    except:
        return False

def is_element_visible(page: Page, selector: str) -> bool:
    element = page.query_selector(selector)
    return element is not None and element.is_visible()

def get_element_text(page: Page, selector: str) -> str:
    element = page.query_selector(selector)
    return element.text_content() if element else ""

def take_screenshot(page: Page, name: str) -> None:
    import os
    os.makedirs("reports/screenshots", exist_ok=True)
    page.screenshot(path=f"reports/screenshots/{name}.png")