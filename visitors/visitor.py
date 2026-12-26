from abc import ABC
from typing import Optional
from faker import Faker
from browsers import Browser
from components import BasePage
from config import Config


class Visitor(ABC):
    faker = Faker()

    def __init__(self, email=None, password=None, bearer_token=None, is_online=False):
        self.email = self.faker.email(domain="epam.com")
        self.password = self.faker.password()
        self.bearer_token = bearer_token
        self.is_online = is_online
        self.browser: Optional[Browser] = None

    def open(self, page: BasePage):
        self.browser = Browser.init_from(Config()).open(page)

    def close_browser(self):
        if self.browser is not None:
            self.browser.close()
