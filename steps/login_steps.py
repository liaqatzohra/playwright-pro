from pytest_bdd import given, when, then
from playwright.sync_api import Page
from pages.login_page import LoginPage
from utils.constants import LOGIN_INPUT, PASSWORD_INPUT, LOGIN_BUTTON

@given("user is on GitHub login page")
def user_on_login_page(page: Page):
    login = LoginPage(page)
    login.goto()
    assert login.is_on_login_page()
    print("✓ User on login page")

@given("user navigates to login")
def user_navigates_to_login(page: Page):
    login = LoginPage(page)
    login.goto()
    print("✓ User navigated to login")

@when("user waits for page to load")
def user_waits_for_load(page: Page):
    page.wait_for_load_state("networkidle")
    print("✓ Page loaded")

@then("user should see login form")
def should_see_login_form(page: Page):
    assert page.query_selector(LOGIN_INPUT) is not None
    assert page.query_selector(PASSWORD_INPUT) is not None
    print("✓ Login form visible")

@then("login page should be accessible")
def login_page_accessible(page: Page):
    assert "/login" in page.url
    print("✓ Login page accessible")

@when("user checks form elements")
def user_checks_elements(page: Page):
    page.query_selector(LOGIN_INPUT)
    print("✓ Checked elements")

@then("username field should exist")
def username_field_exists(page: Page):
    assert page.query_selector(LOGIN_INPUT) is not None
    print("✓ Username field exists")

@then("password field should exist")
def password_field_exists(page: Page):
    assert page.query_selector(PASSWORD_INPUT) is not None
    print("✓ Password field exists")

@then("login button should exist")
def login_button_exists(page: Page):
    assert page.query_selector(LOGIN_BUTTON) is not None
    print("✓ Login button exists")