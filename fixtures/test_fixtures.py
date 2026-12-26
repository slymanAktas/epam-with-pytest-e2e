import pytest
from pyfiglet import Figlet


from config import Config
from context import TestContext


@pytest.fixture(autouse=True)
def setup_test(request):
    context = TestContext.init(request.node.name)

    figlet = Figlet()

    print("\n" + "=" * 75)
    print(figlet.renderText("TAUTO - EPAM"))
    print(figlet.renderText(f"Environment: {Config().environment.upper()}"))
    print("============================ TEST STARTED ============================")

    yield context

    print("============================ TEST FINISHED ===========================")
    TestContext.remove()