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
        self.id = None
        self.created_at = None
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
        self.api_client_list = list()

    def init_browser(self):
        self.browser = BrowserFactory.init_from(self.config).start()
        self.browser_list.append(self.browser)
        return self

    def close_browser(self):
        if self.browser is not None:
            self.browser.close()

    def init_api_client(self):
        self.api_client = ApiClientFactory.init_from(self.config).start()
        self.api_client_list.append(self.api_client)
        return self

    def close_api_client(self):
        if self.api_client is not None:
            self.api_client.close()

    def to_dict(self):
        return {
            "email": self.email,
            "password": self.password,
            "name": self.name
        }
