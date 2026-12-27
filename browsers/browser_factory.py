from config import Config
from enums import BrowserEngines
from browsers.selenium_browser import SeleniumBrowser
from browsers.playwright_browser import PlaywrightBrowser


class BrowserFactory:

    @staticmethod
    def init_from(config: Config):
        match config.ENGINE:
            case BrowserEngines.PLAYWRIGHT:
                return PlaywrightBrowser(config)
            case BrowserEngines.SELENIUM:
                return SeleniumBrowser(config)
            case _:
                raise ValueError(f"Unsupported browser engine: {config.ENGINE}")