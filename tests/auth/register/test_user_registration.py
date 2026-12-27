import pytest

from enums import FlowType
from visitors.tester_factory import TesterFactory


@pytest.fixture
def tester():
    tester = TesterFactory.create(FlowType.UI)
    return tester.init_browser()

class TestUserRegistration:
    def test_register_user_with_valid_credentials_should_create_account(self, tester):
        tester.register()
        print(tester)

    def test_register_user_with_empty_required_fields_should_display_validation_errors(self, tester):
        pass

    def test_register_user_with_mismatched_passwords_should_display_error(self, tester):
        pass