from components.pages.dashboard_page import DashBoardPage
from components.pages.login_page import LoginPage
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
        login_page = LoginPage(self.browser)
        self.browser.go_to(login_page)
        login_page.fill_login_form(self)
        login_page.click_sign_in_btn()
        self.browser.wait_until_url_changes(login_page.url)

    def logout(self):
        dashboard_page = DashBoardPage(self.browser)
        self.browser.go_to(dashboard_page)
        dashboard_page.open_account_menu().click_logout_btn()
        self.browser.wait_until_url_changes(dashboard_page.url)

    def create_task(self):
        pass

    def change_task_status(self):
        pass

    def remove_task(self):
        pass

    def edit_task(self):
        pass
