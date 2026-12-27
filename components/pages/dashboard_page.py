from clients.browsers.browser import Browser
from components import BasePage


class DashBoardPage(BasePage):
    ACCOUNT_MENU = ("css", 'button[aria-label="Account menu"]')
    PROFILE = ("css", 'a[href="/dashboard/profile"]')
    NEW_TASK_BTN = ("xpath", '//button[contains(text(), "New Task")]')
    LOGOUT_BTN = ("xpath", '//*[normalize-space(text())="Log out"]')

    def __init__(self, browser: Browser):
        super().__init__("/dashboard", browser)

    def open_account_menu(self):
        self.browser.click_to(self.browser.find_element(self.ACCOUNT_MENU))
        return self

    def click_logout_btn(self):
        self.browser.click_to(self.browser.find_element(self.LOGOUT_BTN))

