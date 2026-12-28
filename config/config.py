import os
import yaml

from pathlib import Path

from enums import BrowserEngines, BrowserNames, BrowserExecutionMode
from enums.client_types import ApiClientTypes


class Config:

    def __init__(self):
        self.environment = os.getenv("ENV", "test")

        config_path = Path(__file__).parent / "properties" / f"{self.environment}.yaml"

        if not config_path.exists():
            raise FileNotFoundError(f"Configuration file not found: {config_path}")

        with open(config_path, "r", encoding="utf-8") as file:
            self.properties = yaml.safe_load(file) or {}

        self.browser = self.properties.get("browser", {})
        self.application = self.properties.get("application", {})

        engine = os.getenv("ENGINE") or self.browser.get("engine", "playwright")
        self.ENGINE = BrowserEngines(engine)
        self.API_CLIENT = ApiClientTypes(self.browser.get("api_client", "playwright"))
        self.BROWSER_NAME = BrowserNames(self.browser.get("name", "chrome"))
        self.EXECUTION_MODE = BrowserExecutionMode(self.browser.get("mode", "local"))
        self.GRID_URL = self.browser.get("grid_url", "http://localhost:4444")
        self.HEADLESS = self.browser.get("headless", False)
        self.TIMEOUT = self.browser.get("timeout", 30)

        self.BASE_URL = self.application.get("base_url")
        self.SCREENSHOT_PATH = self.properties.get("screenshot_path", "screenshots/")
