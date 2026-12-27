from __future__ import annotations
from abc import ABC, abstractmethod
from config import Config
from context import TestContext
from enums import BrowserNames, BrowserExecutionMode

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from components.pages.basepage import BasePage


class Browser(ABC):
    """
    Defines the common interface and shared browser lifecycle logic
    for all browser implementations.

    This design is primarily based on the Abstraction principle.
    Client classes, including page class, should interact with the
    Browser abstraction rather than concrete implementations such as
    SeleniumBrowser or PlaywrightBrowser.

    Clients only need to know which operations are available, such as
    opening a page, navigating to a page, and closing the browser.
    They do not need to know how these operations are implemented internally.

    It also supports the Dependency Inversion Principle (DIP) by allowing
    high-level test classes to depend on the Browser abstraction instead
    of concrete browser implementations.

    The class also applies the Template Method pattern by defining the
    common browser startup workflow while delegating implementation-specific
    steps to concrete subclasses.
    """

    def __init__(self, config: Config):
        self.config = config

    def _start_browser(self):
        self._select_which_browser()
        return self.select_where_to_browser_up()

    def _select_which_browser(self):
        match self.config.BROWSER_NAME:
            case BrowserNames.CHROME:
                browser = self._start_with_chrome()
            case BrowserNames.FIREFOX:
                browser = self._start_with_firefox()
            case _:
                raise ValueError(f"Unsupported browser: {self.config.BROWSER_NAME}")
        TestContext.get().playwright_browser = browser
        return browser

    def select_where_to_browser_up(self):
        match self.config.EXECUTION_MODE:
            case BrowserExecutionMode.LOCAL:
                return self._init_on_local()
            case BrowserExecutionMode.GRID:
                return self._init_on_grid()
            case _:
                raise ValueError(f"Unsupported execution mode: {self.config.EXECUTION_MODE}")

    @abstractmethod
    def _start_with_chrome(self):
        pass

    @abstractmethod
    def _start_with_firefox(self):
        pass

    @abstractmethod
    def _init_on_local(self):
        pass

    @abstractmethod
    def _init_on_grid(self):
        pass

    @abstractmethod
    def start(self) -> Browser:
        pass

    @abstractmethod
    def close(self):
        pass

    @abstractmethod
    def take_screenshot(self, path):
        pass

    @abstractmethod
    def find_element(self, locator):
        pass

    @abstractmethod
    def go_to(self, page: BasePage) -> BasePage:
        pass

    @abstractmethod
    def click_to(self, element) -> BasePage:
        pass

    @abstractmethod
    def type(self, element, text) -> BasePage:
        pass

    @abstractmethod
    def wait_until_url_to_be(self, url):
        pass

    @abstractmethod
    def wait_until_url_changes(self, current_url):
        pass

    @abstractmethod
    def get_current_url(self) -> str:
        pass

    @abstractmethod
    def has_error_msg_visible_like_that(self, excepted_msg) -> bool:
        pass

    @abstractmethod
    def get_validation_error_msg(self, element) -> bool:
        pass
