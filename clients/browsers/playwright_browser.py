from datetime import datetime
from pathlib import Path
from typing import Optional

from clients.browsers.browser import Browser
from playwright.sync_api import BrowserContext, Page, Locator
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

from components.pages.basepage import BasePage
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
        self.tracing_started = False
        self.trace_path: Optional[Path] = None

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
        self.context.tracing.start(screenshots=True, snapshots=True, sources=True)
        self.tracing_started = True
        self.page: Page = self.context.new_page()
        return self

    def close(self):
        if self.context:
            if self.tracing_started:
                trace_dir = Path("artifacts/traces")
                trace_dir.mkdir(parents=True, exist_ok=True)

                self.trace_path = trace_dir / f"{TestContext.get().scenario_name}_{datetime.now().strftime("%Y-%m-%d_%H-%M")}.zip"

                self.context.tracing.stop(path=str(self.trace_path))
                self.tracing_started = False

            self.context.close()

        if self.browser:
            self.browser.close()

    def take_screenshot(self, path):
        self.page.screenshot(path=str(path))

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

    def wait_until_url_to_be(self, url):
        self.page.wait_for_url(url)

    def wait_until_url_changes(self, current_url: str, timeout: int = 5000):
        try:
            self.page.wait_for_function("(url) => window.location.href !== url", arg=current_url, timeout=timeout)
            return True
        except PlaywrightTimeoutError:
            return False

    def get_current_url(self) -> str:
        return self.page.url

    def has_error_msg_visible_like_that(self, excepted_msg) -> bool:
        return self.page.get_by_text(excepted_msg, exact=True).is_visible()

    def get_validation_error_msg(self, locator: str) -> bool:
        return self.find_element(locator).evaluate("(element) => element.validationMessage")
