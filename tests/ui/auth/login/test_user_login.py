
import pytest
import allure
from hamcrest import assert_that, contains_string, equal_to

from components.pages.login_page import LoginPage
from enums import FlowType
from visitors.tester_factory import TesterFactory


@pytest.fixture
def tester():
    tester = TesterFactory.create(FlowType.UI)
    tester.init_browser()
    tester.register()
    tester.logout()
    return tester


@allure.epic("Authentication")
@allure.feature("User Login")
@allure.label("layer", "UI")
class TestUserLogin:
    def test_login_user_with_valid_credentials_should_create_account(self, tester):
        tester.login()
        assert_that(tester.browser.get_current_url(), contains_string("/1dashboard"))

    def test_login_user_with_empty_email_should_display_validation_errors(self, tester):
        tester.email = ""
        tester.login()
        login_page = LoginPage(tester.browser)
        validation_error_message = tester.browser.get_validation_error_msg(login_page.EMAIL)
        assert_that(validation_error_message, equal_to("Please fill out this field."))

    def test_login_user_with_empty_password_should_display_validation_errors(self, tester):
        tester.email = ""
        tester.login()
        login_page = LoginPage(tester.browser)
        validation_error_message = tester.browser.get_validation_error_msg(login_page.PASSWORD)
        assert_that(validation_error_message, equal_to("Please fill out this field."))
