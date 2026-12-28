import json
from abc import ABC, abstractmethod

from clients.browsers.browser import Browser
from config import Config


class ApiClient(ABC):
    def __init__(self, config: Config):
        self.config = config
        self.api_client = None

    @abstractmethod
    def start(self, browser: Browser = None):
        pass

    @abstractmethod
    def close(self):
        pass

    @abstractmethod
    def get_request(self, endpoint: str, headers=None, params=None, what_i_am_doing=None):
        pass

    @abstractmethod
    def post_request(self, endpoint: str, headers=None, body=None, what_i_am_doing=None):
        pass

    @abstractmethod
    def put_request(self, endpoint: str, headers=None, body=None, what_i_am_doing=None):
        pass

    @abstractmethod
    def fetch_request(self, endpoint: str, headers=None, body=None, what_i_am_doing=None):
        pass

    @abstractmethod
    def delete_request(self, endpoint: str, headers=None, params=None, what_i_am_doing=None):
        pass

    @abstractmethod
    def status(self, response) -> bool:
        pass

    @abstractmethod
    def is_ok(self, response) -> bool:
        pass

    @abstractmethod
    def log_request(self, method, url, body, what_i_am_doing):
        pass

    @abstractmethod
    def log_response(self, response, what_i_am_doing):
        pass
