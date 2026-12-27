from components.pages.register_page import RegisterPage
from .tester import Tester

class UiTester(Tester):
    def register(self):
        register_page = RegisterPage(self.browser)
        self.browser.go_to(register_page)
        register_page.fill_registration_form(self)
        register_page.click_create_account_btn()
        self.browser.wait_until_url_changes(register_page.url)

    def login(self):
        pass

    def create_task(self):
        pass

    def change_task_status(self):
        pass

    def remove_task(self):
        pass

    def edit_task(self):
        pass