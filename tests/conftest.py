import pytest
from playwright.sync_api import sync_playwright
from pyfiglet import Figlet
from config import Config
from context import TestContext


def pytest_sessionstart(session):
    figlet = Figlet()
    print(figlet.renderText("EPAM"))
    print(figlet.renderText(f"Env: {Config().environment.upper()}"))


@pytest.fixture(scope="session")
def playwright_inst():
    with sync_playwright() as playwright:
        yield playwright

@pytest.fixture(autouse=True)
def setup_test(request, playwright_inst):
    context = TestContext.init(request.node.name)
    context.playwright = playwright_inst

    print("============================ TEST STARTED ============================")

    yield context

    try:
        for visitor in context.visitor_list:
            for browser in visitor.browser_list:
                browser.close()
    finally:
        TestContext.remove()
