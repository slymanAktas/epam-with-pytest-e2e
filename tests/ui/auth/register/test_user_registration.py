
import pytest
import allure
from hamcrest import assert_that, contains_string, equal_to

from enums import FlowType
from visitors.tester_factory import TesterFactory


@pytest.fixture
def tester():
    tester = TesterFactory.create(FlowType.UI)
    return tester.init_browser()


@allure.epic("Authentication")
@allure.feature("User Registration")
@allure.label("layer", "UI")
class TestUserRegistration:
    def test_register_user_with_valid_credentials_should_create_account(self, tester):
        tester.register()
        assert_that(tester.browser.get_current_url(), contains_string("/dashboard"))

    def test_register_user_with_empty_required_fields_should_display_validation_errors(self, tester):
        tester.name = ""
        tester.register()
        assert_that(tester.browser.has_error_msg_visible_like_that("Name must be at least 2 characters"))

    def test_register_user_with_mismatched_passwords_should_display_error(self, tester):
        tester.confirm_password = "mismatch_password"
        tester.register()
        assert_that(tester.browser.has_error_msg_visible_like_that("Passwords do not match"))

    def test_register_user_with_name_shorter_than_two_characters_should_display_error(self, tester):
        tester.name = "A"
        tester.register()
        assert_that(tester.browser.has_error_msg_visible_like_that("Name must be at least 2 characters"))

    def test_register_user_with_invalid_email_should_display_error(self, tester):
        tester.email = "invalid-email"
        tester.register()
        assert_that(tester.browser.has_error_msg_visible_like_that("Invalid email address"))

    def test_register_user_with_empty_name_should_display_error(self, tester):
        tester.name = ""
        tester.register()
        assert_that(tester.browser.has_error_msg_visible_like_that("Name must be at least 2 characters"))

    def test_register_user_with_existing_email_should_display_error(self, tester):
        tester.email = "existing_user@example.com"
        tester.register()
        assert_that(tester.browser.has_error_msg_visible_like_that("Email already exists"))

    def test_register_user_with_valid_credentials_should_not_display_validation_errors(self, tester):
        tester.register()
        assert_that(tester.browser.has_error_msg_visible_like_that("Name must be at least 2 characters"), equal_to(False))
        assert_that(tester.browser.has_error_msg_visible_like_that("Passwords do not match"), equal_to(False))
