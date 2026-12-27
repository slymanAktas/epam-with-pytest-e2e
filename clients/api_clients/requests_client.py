import requests

from clients.api_clients.api_client import ApiClient
from clients.browsers.browser import Browser
from config import Config


class RequestsApiClient(ApiClient):
    def __init__(self, config:Config):
        super().__init__(config)
        self.session = None

    def start(self, browser: Browser = None):
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})
        self.session.verify = True
        return self

    def close(self):
        self.session.close()

    def get(self):
        pass

    def post(self):
        pass

    def put(self):
        pass

    def fetch(self):
        pass

    def delete(self):
        pass