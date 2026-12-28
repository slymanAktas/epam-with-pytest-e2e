from clients.api_clients.api_client import ApiClient
from components.services.base_service import BaseService
from context import TestContext
from visitors.visitor import Visitor


class RegisterService(BaseService):
    REGISTER_ENDPOINT = "/api/auth/register"

    def register(self, visitor: Visitor):
        response = visitor.api_client.post_request(endpoint=self.REGISTER_ENDPOINT, body=visitor.to_dict(), what_i_am_doing = "Register to the system")
        TestContext.get().all_responses["register_response"] = response
        TestContext.get().last_response = response
        if visitor.api_client.is_ok(response):
            visitor.id = response.json()["user"]["id"]
            visitor.created_at = response.json()["user"]["createdAt"]

        return response
