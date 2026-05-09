from behave import given, then, when

from common.assertions import assert_contains
from common.yaml_loader import read_yaml
from ui.pages.login_page import LoginPage


@given("I open the login page")
def step_open_login_page(context):
    context.login_data = read_yaml("data/ui/login.yaml")["valid_user"]
    context.login_page = LoginPage(
        context.driver,
        context.app_config["base_url"],
        context.app_config.get("timeout", 10),
    )
    context.login_page.load(context.login_data["path"])


@when("I login with valid credentials")
def step_login_with_valid_credentials(context):
    context.login_page.login(
        context.login_data["username"],
        context.login_data["password"],
    )


@then("I should see the login success message")
def step_should_see_success_message(context):
    actual_message = context.login_page.success_message()
    assert_contains(actual_message, context.login_data["expected_message"])
