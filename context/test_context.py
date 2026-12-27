from __future__ import annotations
from threading import local
from playwright.sync_api import Browser as PlaywrightBrowserInstance, Playwright, Page
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from clients.browsers.browser import Browser as BrowserAbstraction


class TestContext:
    _contexts = local()

    def __init__(self, scenario_name):
        self.scenario_name = scenario_name
        self.browser: Optional[BrowserAbstraction] = None
        self.playwright: Optional[Playwright] = None
        self.playwright_browser: Optional[PlaywrightBrowserInstance] = None
        self.page: Optional[Page] = None
        self.test_data = {}
        self.all_responses = {}
        self.last_response = None
        self.last_request = None
        self.visitor_list = list()

    @classmethod
    def init(cls, scenario_name):
        initialized_context = cls(scenario_name)
        cls._contexts.instance = initialized_context
        return initialized_context

    @classmethod
    def get(cls):
        return getattr(cls._contexts, "instance", None)

    @classmethod
    def remove(cls):
        if hasattr(cls._contexts, "instance"):
            del cls._contexts.instance

    @classmethod
    def close_all_browser(cls):
        for visitor in cls.get().visitor_list:
            for browser in visitor.browser_list:
                browser.close()
