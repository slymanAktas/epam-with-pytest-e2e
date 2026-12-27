from abc import ABC
from typing import Optional
from faker import Faker

from clients.api_clients.api_client import ApiClient
from clients.api_clients.api_client_factory import ApiClientFactory
from clients.browsers.browser import Browser
from clients.browsers.browser_factory import BrowserFactory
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
        self.config = Config()
        self.browser: Optional[Browser] = None
        self.browser_list = list()
        self.api_client: Optional[ApiClient] = None

    def init_browser(self):
        self.browser = BrowserFactory.init_from(self.config).start()
        self.browser_list.append(self.browser)
        return self

    def close_browser(self):
        if self.browser is not None:
            self.browser.close()

    def init_api_client(self):
        self.api_client = ApiClientFactory.init_from(self.config).start()

    def close_api_client(self):
        pass
