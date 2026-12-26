import pytest
from pyfiglet import Figlet
from config import Config
from context import TestContext


def pytest_sessionstart(session):
    figlet = Figlet()
    print("\n" + "=" * 75)
    print(figlet.renderText("EPAM"))
    print(figlet.renderText(f"Environment: {Config().environment.upper()}"))


@pytest.fixture(autouse=True)
def setup_test(request):
    context = TestContext.init(request.node.name)

    print("============================ TEST STARTED ============================")

    yield context

    print("============================ TEST FINISHED ===========================")
    for visitor in context.visitor_list:
        for browser in visitor.browser_list:
            browser.close()
    TestContext.remove()
