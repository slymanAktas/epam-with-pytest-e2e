from clients.api_clients.api_client import ApiClient
from clients.browsers.playwright_browser import PlaywrightBrowser
from config import Config
from context import TestContext


class PlaywrightApiClient(ApiClient):
    def __init__(self, config: Config):
        super().__init__(config)
        self.api_client = None

    def start(self, playwright_browser: PlaywrightBrowser = None):
        if playwright_browser is None:
            self.api_client = TestContext.get().playwright.request.new_context(base_url=self.config.BASE_URL)
        else:
            self.api_client = playwright_browser.context.request

        self.api_client.tracing.start()
        return self

    def close(self):
        self.api_client.dispose()
        self.api_client.tracing.stop(path="api-trace.zip")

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
