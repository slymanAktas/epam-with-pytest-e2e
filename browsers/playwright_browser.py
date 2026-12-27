from typing import Optional

from browsers import Browser
from playwright.sync_api import sync_playwright, BrowserContext, Page, Locator

from components import BasePage
from config import Config
from context import TestContext


class PlaywrightBrowser(Browser):
    def __init__(self, config: Config):
        super().__init__(config)
        self.config = config
        self.playwright = TestContext.get().playwright
        self.browser_type = None
        self.browser = self._start_browser()
        self.context: Optional[BrowserContext] = None
        self.page: Optional[Page] = None

    def _start_with_chrome(self):
        self.browser_type = self.playwright.chromium

    def _start_with_firefox(self):
        self.browser_type = self.playwright.firefox

    def _init_on_local(self):
        return self.browser_type.launch(headless=self.config.HEADLESS)

    def _init_on_grid(self):
        return self.playwright.chromium.connect_over_cdp(self.config.GRID_URL)

    def start(self) -> Browser:
        self.context = self.browser.new_context()
        self.page: Page = self.context.new_page()
        return self

    def find_element(self, locator):
        strategy, value = locator

        match strategy:
            case "css":
                return self.page.locator(value)
            case "xpath":
                return self.page.locator(f"xpath={value}")
            case _:
                raise ValueError(f"Unsupported locator strategy: {strategy}")

    def go_to(self, page_source: BasePage) -> Browser:
        self.page.goto(page_source.url)
        return self

    def click_to(self, element: Locator) -> Browser:
        element.click()
        return self

    def type(self, element: Locator, text: str) -> Browser:
        element.type(text)
        return self

    def close(self):
        if self.page:
            self.page.close()

        if self.context:
            self.context.close()

        if TestContext.get().playwright_browser is not None:
            TestContext.get().playwright_browser.close()
