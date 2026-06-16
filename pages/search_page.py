from pages.base_page import BasePage
from utils.constants import HOME_URL, SEARCH_INPUT


class SearchPage(BasePage):
    def goto(self) -> None:
        self.navigate(HOME_URL)

    def search(self, query: str) -> None:
        self.goto()
        search_box = self.page.query_selector(SEARCH_INPUT)
        if search_box:
            search_box.click()
            search_box.fill(query)
            search_box.press("Enter")
            self.wait(2000)

    def is_search_box_visible(self) -> bool:
        return self.is_visible(SEARCH_INPUT)