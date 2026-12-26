from selenium import webdriver

from browsers import Browser
from components import BasePage
from config import Config


class SeleniumBrowser(Browser):
    def __init__(self, config: Config):
        self.config = config
        self.browser_type = None
        self.driver = self._start_browser()

    def _start_chrome(self):
        self.browser_type = webdriver.Chrome

    def _start_firefox(self):
        self.browser_type = webdriver.Firefox

    def _init_local(self):
        return self.browser_type()

    def _init_grid(self):
        return webdriver.Remote(command_executor=self.config.GRID_URL,options=self.driver.ChromeOptions())

    def open(self, page: BasePage) -> Browser:
        return self

    def go_to(self, page: BasePage) -> BasePage:
        pass

    def close(self):
        pass
