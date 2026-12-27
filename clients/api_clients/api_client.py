from abc import ABC, abstractmethod

from clients.browsers.browser import Browser
from config import Config


class ApiClient(ABC):
    def __init__(self, config: Config):
        self.config = config

    @abstractmethod
    def start(self, browser:Browser = None):
        pass

    @abstractmethod
    def close(self):
        pass

    @abstractmethod
    def get(self):
        pass

    @abstractmethod
    def post(self):
        pass

    @abstractmethod
    def put(self):
        pass

    @abstractmethod
    def fetch(self):
        pass

    @abstractmethod
    def delete(self):
        pass
