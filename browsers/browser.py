from __future__ import annotations

from abc import ABC, abstractmethod

from browsers import PlaywrightBrowser, SeleniumBrowser
from components import BasePage
from config import Config
from enums import BrowserEngines, BrowserNames, BrowserExecutionMode


class Browser(ABC):
    @staticmethod
    def init_from(config: Config) -> Browser:
        match config.ENGINE:
            case BrowserEngines.PLAYWRIGHT:
                return PlaywrightBrowser(config)
            case BrowserEngines.SELENIUM:
                return SeleniumBrowser(config)
            case _:
                raise ValueError(f"Unsupported browser engine: {config.ENGINE}")

    def _start_browser(self):
        which_browser = self._decide_which_browser()
        return self._launch_browser_on(which_browser)

    def _decide_which_browser(self):
        browser_name = Config().BROWSER_NAME
        match browser_name:
            case BrowserNames.CHROME:
                return self._start_chrome()
            case BrowserNames.FIREFOX:
                return self._start_firefox()
            case _:
                raise ValueError(f"Unsupported browser: {browser_name}")

    def _launch_browser_on(self, browser_type):
        match Config().EXECUTION_MODE:
            case BrowserExecutionMode.LOCAL:
                return self._init_local()
            case BrowserExecutionMode.GRID:
                 return self._init_grid()

    @abstractmethod
    def _start_chrome(self):
        pass

    @abstractmethod
    def _start_firefox(self):
        pass

    @abstractmethod
    def _init_local(self):
        pass

    @abstractmethod
    def _init_grid(self):
        pass

    @abstractmethod
    def open(self, page: BasePage) -> Browser:
        pass

    @abstractmethod
    def go_to(self, page: BasePage) -> BasePage:
        pass

    @abstractmethod
    def close(self):
        pass
