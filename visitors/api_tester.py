from components.services.login_service import LoginService
from components.services.register_service import RegisterService
from .tester import Tester

class ApiTester(Tester):
    def register(self):
        register_service = RegisterService()
        return register_service.register(self)

    def login(self):
        login_service = LoginService()
        return login_service.login(self)

    def logout(self):
        pass

    def create_task(self):
        pass

    def change_task_status(self):
        pass

    def remove_task(self):
        pass

    def edit_task(self):
        pass

    def registration_credential(self):
        return {
            "email": self.email,
            "password": self.password,
            "name": self.name
        }

    def login_credential(self):
        return {
            "email": self.email,
            "password": self.password
        }

