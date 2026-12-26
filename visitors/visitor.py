from abc import ABC
from typing import Optional
from browsers import Browser
from components import BasePage
from config import Config


class Visitor(ABC):
    def __init__(self, email, password, bearer_token=None, is_online=False):
        self.email = email
        self.password = password
        self.bearer_token = bearer_token
        self.is_online = is_online
        self.browser: Optional[Browser] = None

    def open(self, page: BasePage):
        self.browser = Browser.init_from(Config()).open(page)

    def close_browser(self):
        if self.browser is not None:
            self.browser.close()
