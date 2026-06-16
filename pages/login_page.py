from pages.base_page import BasePage
from utils.constants import LOGIN_URL, LOGIN_INPUT, PASSWORD_INPUT, LOGIN_BUTTON


class LoginPage(BasePage):
    def goto(self) -> None:
        self.navigate(LOGIN_URL)

    def enter_username(self, username: str) -> None:
        self.fill(LOGIN_INPUT, username)

    def enter_password(self, password: str) -> None:
        self.fill(PASSWORD_INPUT, password)

    def click_login(self) -> None:
        self.click(LOGIN_BUTTON)
        self.wait(2000)

    def login(self, username: str, password: str) -> None:
        self.goto()
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def is_on_login_page(self) -> bool:
        return "/login" in self.url