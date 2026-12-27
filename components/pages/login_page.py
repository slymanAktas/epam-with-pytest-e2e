from clients.browsers.browser import Browser
from components import BasePage
from visitors.visitor import Visitor


class LoginPage(BasePage):
    EMAIL = ("css", 'input[type="email"]')
    PASSWORD = ("css", 'input[type="password"]')
    SIGN_IN_BTN = ("xpath", '//button[contains(text(), "Sign in")]')
    REGISTER = ("xpath", '//a[@href="/register"]')
    TRY_PRIVATE_BOARD = ("xpath", '//button[contains(text(), "Try a private board")]')

    def __init__(self, browser: Browser):
        super().__init__("/login", browser)

    def fill_login_form(self, visitor: Visitor):
        self.browser.type(self.browser.find_element(self.EMAIL), visitor.email)
        self.browser.type(self.browser.find_element(self.PASSWORD), visitor.password)

    def click_sign_in_btn(self):
        self.browser.click_to(self.browser.find_element(self.SIGN_IN_BTN))
