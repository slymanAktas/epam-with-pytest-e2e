from components.services.base_service import BaseService
from context import TestContext
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from visitors.api_tester import ApiTester


class LoginService(BaseService):
    LOGIN_ENDPOINT = "/api/auth/login"

    def login(self, tester: ApiTester):
        response = tester.api_client.post_request(
            endpoint=self.LOGIN_ENDPOINT,
            body=tester.login_credential(),
            what_i_am_doing=f"Login to the system with '{tester.email}' and '{tester.password}'"
        )
        TestContext.get().all_responses["login_response"] = response
        if tester.api_client.is_ok(response):
            tester.bearer_token = response.json()["access_token"]
            tester.is_online = True

        return response

    def logout(self, tester: ApiTester):
        pass
