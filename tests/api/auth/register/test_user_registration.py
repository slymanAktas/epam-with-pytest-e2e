import pytest
import allure
from hamcrest import assert_that, equal_to, not_none, is_not, empty

from enums import FlowType
from visitors.tester_factory import TesterFactory


@pytest.fixture
def tester():
    tester = TesterFactory.create(FlowType.API)
    return tester.init_api_client()


@allure.epic("Authentication")
@allure.feature("User Registration")
@allure.label("layer", "API")
class TestUserRegistration:
    @allure.title("Register user with valid credentials")
    def test_register_user_with_valid_credentials_should_create_account(self, tester):
        response = tester.register()

        assert_that(tester.api_client.status(response), equal_to(201))
        assert_that(response.json()["message"], equal_to("User created successfully"))
        assert_that(response.json()["user"]["email"], equal_to(tester.email))
        assert_that(response.json()["user"]["id"], not_none())

    @allure.title("Register user with existing email")
    def test_register_user_with_existing_email_should_return_conflict(self, tester):
        tester.register()
        response = tester.register()

        assert_that(tester.api_client.status(response), equal_to(409))

    @allure.title("Register user with invalid email")
    def test_register_user_with_invalid_email_should_be_rejected(self, tester):
        tester.email = "invalid-email"
        response = tester.register()
        assert_that(tester.api_client.status(response), equal_to(400))

    @allure.title("Register user with empty email")
    def test_register_user_with_empty_email_should_be_rejected(self, tester):
        tester.email = ""
        response = tester.register()
        assert_that(tester.api_client.status(response), equal_to(400))

    @allure.title("Register user with empty password")
    def test_register_user_with_empty_password_should_be_rejected(self, tester):
        tester.password = ""
        response = tester.register()
        assert_that(tester.api_client.status(response), equal_to(400))
