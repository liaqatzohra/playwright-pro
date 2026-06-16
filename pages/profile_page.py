from pages.base_page import BasePage
from utils.constants import HOME_URL


class ProfilePage(BasePage):
    def goto(self) -> None:
        self.navigate(HOME_URL)

    def is_on_github(self) -> bool:
        return "github.com" in self.url

    def get_page_title(self) -> str:
        return self.title