from enum import Enum

class BrowserEngines(Enum):
    PLAYWRIGHT = "playwright"
    SELENIUM = "selenium"

class BrowserNames(Enum):
    CHROME = "chrome"
    FIREFOX = "firefox"

class BrowserExecutionMode(Enum):
    LOCAL = "local"
    GRID = "grid"

class ApiClientTypes(Enum):
    PLAYWRIGHT_CLIENT = "playwright-api-client"
    REQUESTS_CLIENT = "requests-api-client"