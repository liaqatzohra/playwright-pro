from pytest_bdd import scenarios
from steps.login_steps import *  # imports all your step definitions

scenarios('../features/login.feature')