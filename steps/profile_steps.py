from pytest_bdd import given, when, then
from playwright.sync_api import Page
from pages.profile_page import ProfilePage
from utils.constants import BASE_URL

@given("user navigates to GitHub")
def user_navigates_github(page: Page):
    profile = ProfilePage(page)
    profile.goto()
    print("✓ User navigated to GitHub")

@then("user should be on GitHub website")
def user_on_github(page: Page):
    assert "github.com" in page.url
    print("✓ On GitHub website")

@then("page title should contain GitHub")
def page_title_contains_github(page: Page):
    assert "GitHub" in page.title()
    print("✓ Page title contains GitHub")

@given("user is on GitHub website")
def user_on_github_website(page: Page):
    page.goto(BASE_URL)
    print("✓ On GitHub website")

@when("user waits for page to load")
def wait_for_load(page: Page):
    page.wait_for_load_state("networkidle")
    print("✓ Page loaded")

@then("GitHub page should be accessible")
def github_accessible(page: Page):
    assert "github.com" in page.url
    print("✓ GitHub accessible")

@then("page should have correct domain")
def correct_domain(page: Page):
    assert "github.com" in page.url
    print("✓ Correct domain")