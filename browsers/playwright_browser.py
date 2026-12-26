from typing import Optional

from browsers import Browser
from playwright.sync_api import sync_playwright, BrowserContext, Page

from components import BasePage
from config import Config


class PlaywrightBrowser(Browser):
    def __init__(self, config: Config):
        self.config = config
        self.playwright = sync_playwright().start()
        self.browser_type = None
        self.browser = self._start_browser()
        self.context: Optional[BrowserContext] = None
        self.page: Optional[Page] = None

    def _start_chrome(self):
        self.browser_type = self.playwright.chromium

    def _start_firefox(self):
        self.browser_type = self.playwright.firefox

    def _init_local(self):
        return self.browser_type.launch(headless=self.config.HEADLESS)

    def _init_grid(self):
        return self.playwright.chromium.connect_over_cdp(self.config.GRID_URL)

    def open(self, page: BasePage) -> Browser:
        self.context = self.browser.new_context()
        self.page = self.context.new_page()
        return self.page

    def go_to(self, page: BasePage) -> BasePage:
        pass

    def close(self):
        pass
