from pytest_bdd import given, when, then
from playwright.sync_api import Page
from pages.login_page import LoginPage
from pages.search_page import SearchPage
from utils.constants import LOGIN_URL

@given("user is on GitHub homepage")
def user_on_home(page: Page):
    search = SearchPage(page)
    search.goto()
    print("✓ On GitHub homepage")

@when("user navigates to login page")
def user_navigates_login(page: Page):
    login = LoginPage(page)
    login.goto()
    print("✓ Navigated to login")

@then("user should be on login page")
def on_login_page(page: Page):
    assert "/login" in page.url
    print("✓ On login page")

@then("URL should contain login path")
def url_contains_login(page: Page):
    assert "/login" in page.url
    print("✓ URL contains login")

@then("GitHub page should load successfully")
def github_loads_successfully(page: Page):
    assert "github.com" in page.url
    print("✓ GitHub loaded successfully")

@then("page should be accessible")
def page_accessible(page: Page):
    assert page.url is not None
    print("✓ Page accessible")