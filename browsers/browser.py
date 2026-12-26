from __future__ import annotations
from abc import ABC, abstractmethod
from components import BasePage
from config import Config
from enums import BrowserEngines, BrowserNames, BrowserExecutionMode


class Browser(ABC):

    def __init__(self, config: Config):
        self.config = config

    @staticmethod
    def init_from(config: Config) -> Browser:
        from browsers import SeleniumBrowser, PlaywrightBrowser

        match config.ENGINE:
            case BrowserEngines.PLAYWRIGHT:
                return PlaywrightBrowser(config)
            case BrowserEngines.SELENIUM:
                return SeleniumBrowser(config)
            case _:
                raise ValueError(f"Unsupported browser engine: {config.ENGINE}")

    def _start_browser(self):
        self._select_which_browser()
        return self.select_where_to_browser_up()

    def _select_which_browser(self):
        match self.config.BROWSER_NAME:
            case BrowserNames.CHROME:
                return self._start_with_chrome()
            case BrowserNames.FIREFOX:
                return self._start_with_firefox()
            case _:
                raise ValueError(f"Unsupported browser: {self.config.BROWSER_NAME}")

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
    def open(self, page: BasePage) -> Browser:
        pass

    @abstractmethod
    def go_to(self, page: BasePage) -> BasePage:
        pass

    @abstractmethod
    def close(self):
        pass
