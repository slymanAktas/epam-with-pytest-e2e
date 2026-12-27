from clients.browsers.browser import Browser
from config import Config


class BasePage:
    def __init__(self, endpoint: str, browser: Browser):
        self.url = Config().BASE_URL + endpoint
        self.browser = browser
