from components.services.base_service import BaseService
from context import TestContext
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from visitors.api_tester import ApiTester


class RegisterService(BaseService):
    REGISTER_ENDPOINT = "/api/auth/register"

    def register(self, tester: ApiTester):
        response = tester.api_client.post_request(
            endpoint=self.REGISTER_ENDPOINT,
            body=tester.registration_credential(),
            what_i_am_doing=f"Register to the system with '{tester.email}' and '{tester.password}'"
        )
        TestContext.get().all_responses["register_response"] = response
        if tester.api_client.is_ok(response):
            tester.id = response.json()["user"]["id"]
            tester.created_at = response.json()["user"]["createdAt"]

        return response
