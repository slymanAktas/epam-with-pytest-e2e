from abc import ABC
from typing import Optional
from faker import Faker
from browsers.browser import Browser
from browsers.browser_factory import BrowserFactory
from config import Config


class Visitor(ABC):
    faker = Faker()

    def __init__(self, email=None, password=None, bearer_token=None, is_online=False):
        self.name = self.faker.name()
        self.email = self.faker.email(domain="epam.com")
        self.password = self.faker.password()
        self.confirm_password = self.password
        self.bearer_token = bearer_token
        self.is_online = is_online
        self.browser: Optional[Browser] = None
        self.browser_list = list()

    def init_browser(self):
        self.browser = BrowserFactory.init_from(Config()).start()
        self.browser_list.append(self.browser)
        return self

    def close_browser(self):
        if self.browser is not None:
            self.browser.close()
