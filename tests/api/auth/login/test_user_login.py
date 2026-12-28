
import allure
import pytest
from hamcrest import assert_that, is_not, none, equal_to, instance_of

from enums import FlowType
from visitors.tester_factory import TesterFactory


@pytest.fixture
def tester():
    tester = TesterFactory.create(FlowType.API)
    tester.init_api_client()
    tester.register()
    return tester


@allure.epic("Authentication")
@allure.feature("User Login")
@allure.label("layer", "API")
class TestUserLogin:
    def test_login_user_with_valid_credentials_should_create_account(self, tester):
        response = tester.login()
        assert_that(tester.is_online)
        assert_that(response.json()["access_token"], is_not(none()))
        assert_that(response.json()["token_type"], equal_to("Bearer"))
        assert_that(response.json()["expires_in"], instance_of(int))

    def test_login_user_with_invalid_password_should_return_401(self, tester):
        tester.email = "nonexisting@epam.com"
        response = tester.login()
        assert_that(tester.api_client.status(response), equal_to(401))

    def test_login_user_with_non_existing_email_should_return_401(self, tester):
        tester.email = "nonexisting@epam.com"
        response = tester.login()
        assert_that(tester.api_client.status(response), equal_to(401))

    def test_login_user_with_invalid_email_format_should_return_400(self, tester):
        tester.email = "invalid-email"
        response = tester.login()
        assert_that(tester.api_client.status(response), equal_to(400))

    def test_login_user_without_email_should_return_400(self, tester):
        tester.email = ""
        response = tester.login()
        assert_that(tester.api_client.status(response), equal_to(400))

    def test_login_user_with_wrong_password_should_return_401(self, tester):
        tester.password = "wrong_password"
        response = tester.login()
        assert_that(tester.api_client.status(response), equal_to(401))

    def test_login_user_without_password_should_return_400(self, tester):
        tester.password = ""
        response = tester.login()
        assert_that(tester.api_client.status(response), equal_to(400))