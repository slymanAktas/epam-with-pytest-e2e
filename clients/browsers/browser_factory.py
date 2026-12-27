from clients.browsers.browser import Browser
from config import Config
from enums import BrowserEngines
from clients.browsers.selenium_browser import SeleniumBrowser
from clients.browsers.playwright_browser import PlaywrightBrowser


class BrowserFactory:

    @staticmethod
    def init_from(config: Config) -> Browser:
        match config.ENGINE:
            case BrowserEngines.PLAYWRIGHT:
                return PlaywrightBrowser(config)
            case BrowserEngines.SELENIUM:
                return SeleniumBrowser(config)
            case _:
                raise ValueError(f"Unsupported browser engine: {config.ENGINE}")
