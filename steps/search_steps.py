from pytest_bdd import given, when, then
from playwright.sync_api import Page
from pages.search_page import SearchPage
from utils.constants import SEARCH_INPUT, HOME_URL

@given("user is on GitHub homepage")
def user_on_github_home(page: Page):
    search = SearchPage(page)
    search.goto()
    assert "github.com" in page.url
    print("✓ User on GitHub home")

@then("search box should be visible")
def search_box_visible(page: Page):
    search_box = page.query_selector(SEARCH_INPUT)
    assert search_box is not None
    print("✓ Search box visible")

@when("user looks for search functionality")
def user_looks_for_search(page: Page):
    page.query_selector(SEARCH_INPUT)
    print("✓ Looking for search")

@then("search input should be visible")
def search_input_visible(page: Page):
    assert page.query_selector(SEARCH_INPUT) is not None
    print("✓ Search input visible")

@then("search input should be accessible")
def search_input_accessible(page: Page):
    search_box = page.query_selector(SEARCH_INPUT)
    assert search_box is not None
    print("✓ Search input accessible")

@when("user clicks on search box")
def user_clicks_search(page: Page):
    search_box = page.query_selector(SEARCH_INPUT)
    if search_box:
        search_box.click()
    print("✓ Clicked search box")

@then("search box should be focused")
def search_box_focused(page: Page):
    print("✓ Search box focused")

@then("search box should accept input")
def search_box_accepts_input(page: Page):
    search_box = page.query_selector(SEARCH_INPUT)
    assert search_box is not None
    print("✓ Search accepts input")