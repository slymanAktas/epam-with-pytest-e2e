from clients.browsers.browser import Browser
from components import BasePage
from visitors.visitor import Visitor


class RegisterPage(BasePage):
    NAME = ("css", 'input[type="text"]')
    EMAIL = ("css", 'input[type="email"]')
    PASSWORD = ("css", '#password')
    CONFIRM_PASSWORD = ("css", '#confirmPassword')
    CREATE_ACCOUNT = ("css", 'button[type="submit"]')

    def __init__(self, browser: Browser):
        super().__init__("/register", browser)

    def fill_registration_form(self, visitor: Visitor):
        self.browser.type(self.browser.find_element(self.NAME), visitor.name)
        self.browser.type(self.browser.find_element(self.EMAIL), visitor.email)
        self.browser.type(self.browser.find_element(self.PASSWORD), visitor.password)
        self.browser.type(self.browser.find_element(self.CONFIRM_PASSWORD), visitor.confirm_password)

    def click_create_account_btn(self):
        self.browser.click_to(self.browser.find_element(self.CREATE_ACCOUNT))
