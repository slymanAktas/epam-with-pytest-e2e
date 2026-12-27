from selenium import webdriver

from browsers import Browser
from components import BasePage
from config import Config
from selenium.webdriver.common.by import By


class SeleniumBrowser(Browser):
    def __init__(self, config: Config):
        super().__init__(config)
        self.config = config
        self.browser_type = None
        self.driver = self._start_browser()

    def _start_with_chrome(self):
        self.browser_type = webdriver.Chrome

    def _start_with_firefox(self):
        self.browser_type = webdriver.Firefox

    def _init_on_local(self):
        return self.browser_type()

    def _init_on_grid(self):
        return webdriver.Remote(command_executor=self.config.GRID_URL, options=self.driver.ChromeOptions())

    def start(self) -> Browser:
        return self

    def find_element(self, locator):
        strategy, value = locator

        match strategy:
            case "css":
                return self.driver.find_element(By.CSS_SELECTOR, value)
            case "xpath":
                return self.driver.find_element(By.XPATH, value)
            case _:
                raise ValueError(f"Unsupported locator strategy: {strategy}")

    def go_to(self, page: BasePage) -> BasePage:
        pass

    def click_to(self, element:By) -> BasePage:
        pass

    def type(self, element, text) -> BasePage:
        pass

    def close(self):
        self.driver.close()
        self.driver.quit()
