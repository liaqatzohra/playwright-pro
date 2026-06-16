import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://github.com")
HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
TEST_USERNAME = os.getenv("TEST_USERNAME", "octocat")
TEST_PASSWORD = os.getenv("TEST_PASSWORD", "password123")

LOGIN_URL = f"{BASE_URL}/login"
HOME_URL = BASE_URL

LOGIN_INPUT = "#login_field"
PASSWORD_INPUT = "#password"
LOGIN_BUTTON = "input[type='submit'][value='Sign in']"
ERROR_MESSAGE = ".flash-error"
SEARCH_INPUT = "[placeholder*='Search']"