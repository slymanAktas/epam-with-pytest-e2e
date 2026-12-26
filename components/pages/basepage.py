from config import Config


class BasePage:
    def __init__(self, endpoint):
        self.url = Config().BASE_URL + endpoint