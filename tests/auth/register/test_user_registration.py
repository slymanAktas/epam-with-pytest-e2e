import pytest

from enums import FlowType
from visitors.tester_factory import TesterFactory


class TestUserRegistration:
    def test_register_user_with_valid_credentials_should_create_account(self):
        tester = TesterFactory.create(FlowType.UI)
        tester.register()
        tester.should

    def test_register_user_with_empty_required_fields_should_display_validation_errors(self):
        pass

    def test_register_user_with_mismatched_passwords_should_display_error(self):
        pass