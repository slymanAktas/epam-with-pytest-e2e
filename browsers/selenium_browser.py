from selenium.common import NoSuchElementException
from selenium.common import TimeoutException as SeleniumTimeoutError
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from browsers.browser import Browser
from components import BasePage
from config import Config
from selenium.webdriver.common.by import By


class SeleniumBrowser(Browser):
    def __init__(self, config: Config):
        super().__init__(config)
        self.config = config
        self.browser_type = None
        self.driver = self._start_browser()
        self.wait = ExtraSeleniumWaits(self.driver)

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

    def close(self):
        self.driver.close()
        self.driver.quit()

    def take_screenshot(self, path):
        self.driver.save_screenshot(str(path))

    def find_element(self, locator):
        strategy, value = locator

        match strategy:
            case "css":
                return self.driver.find_element(By.CSS_SELECTOR, value)
            case "xpath":
                return self.driver.find_element(By.XPATH, value)
            case _:
                raise ValueError(f"Unsupported locator strategy: {strategy}")

    def go_to(self, page: BasePage):
        self.driver.get(page.url)
        self.wait.until_for_page_load()

    def click_to(self, element: WebElement):
        self.wait.until_for_visible_of(element)
        self.wait.until_until_clickable(element)
        element.click()
        self.wait.until_for_page_load()

    def click_to_by(self, by: tuple[str, str]):
        self.wait.visibility_wait(by)
        self.wait.until_for_presence_of(by)
        self.driver.find_element(by).click()
        self.wait.until_for_page_load()

    def type(self, element, text):
        self.wait.until_for_visible_of(element)
        element.send_keys(text)
        self.wait.until_for_page_load()

    def wait_until_url_to_be(self, url):
        return WebDriverWait(self.driver, 5).until(EC.url_to_be(url))

    def wait_until_url_changes(self, current_url: str, timeout: int = 5) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(EC.url_changes(current_url))
            return True
        except SeleniumTimeoutError:
            return False

    def get_current_url(self) -> str:
        return self.driver.current_url

    def has_error_msg_visible_like_that(self, excepted_msg) -> bool:
        elements = self.driver.find_elements(
            By.XPATH, f"//*[normalize-space(text())='{excepted_msg}']"
        )
        return any(element.is_displayed() for element in elements)

    def get_validation_error_msg(self, element: WebElement) -> bool:
        return self.driver.execute_script("return arguments[0].validationMessage;", self.find_element(element))


class ExtraSeleniumWaits:
    def __init__(self, driver):
        self.driver = driver

    # Wait for WebElement

    def until_for_visible_of(self, element: WebElement, seconds: int = 3):
        return WebDriverWait(self.driver, seconds).until(EC.visibility_of(element))

    def until_until_clickable(self, element: WebElement, seconds: int = 5):
        return WebDriverWait(self.driver, seconds).until(EC.element_to_be_clickable(element))

    # Wait for By

    def visibility_wait(self, by: tuple[str, str], timeout: int = 5) -> WebElement:
        return (
            WebDriverWait(self.driver, timeout, poll_frequency=0.1, ignored_exceptions=(NoSuchElementException,))
            .until(EC.visibility_of_element_located(by)))

    def wait_for_visibility_of(self, by: tuple[str, str], seconds: int = 5):
        return WebDriverWait(self.driver, seconds).until(EC.visibility_of_element_located(by))

    def until_for_presence_of(self, by: tuple[str, str], seconds: int = 5):
        return WebDriverWait(self.driver, seconds).until(EC.presence_of_element_located(by))

    # Wait for page
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC

    def until_for_page_load(self, timeout: int = 10, spinner: tuple[str, str] = None):
        wait = WebDriverWait(self.driver, timeout)

        # Wait until document is fully loaded
        wait.until(lambda driver: driver.execute_script("return document.readyState") == "complete")

        # Wait until spinner disappears, if provided
        if spinner:
            wait.until(EC.invisibility_of_element_located(spinner))
