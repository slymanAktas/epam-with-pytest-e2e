import os

import pytest
from playwright.sync_api import sync_playwright
from pyfiglet import Figlet

from config import Config
from context import TestContext
from utils.test_artifact_manager import TestArtifactManager


# Captures pytest reports and collects failure artifacts.
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)

    context = item.funcargs.get("setup_test")

    # Take screenshot and attach it to Allure while the browser is still open.
    if context and is_failed_test_execution(report):
        TestArtifactManager.attach_failure_screenshots(item, context)

    # Attach the tracing ZIP to Allure after browser cleanup.
    if context and is_failed_test_teardown(report, item):
        TestArtifactManager.attach_failed_playwright_trace_log(item, context)


def is_failed_test_execution(report):
    return report.when == "call" and report.failed


def is_failed_test_teardown(report, item):
    call_report = getattr(item, "rep_call", None)
    return (
            report.when == "teardown"
            and call_report is not None
            and call_report.failed
    )


def pytest_addoption(parser):
    parser.addoption(
        "--env",
        action="store",
        default="test",
        help="Environment: dev or test"
    )

    parser.addoption(
        "--engine",
        action="store",
        default=None,
        choices=["playwright", "selenium"],
        help="Browser engine: playwright or selenium"
    )


# Sets the selected environment as an environment variable.
def pytest_configure(config):
    os.environ["ENV"] = config.getoption("--env")

    engine = config.getoption("--engine")

    if engine:
        os.environ["ENGINE"] = engine
    else:
        os.environ.pop("ENGINE", None)


# Prints framework information when the test session starts.
def pytest_sessionstart(session):
    figlet = Figlet(width=200)
    print(figlet.renderText(f"Via :  {Config().ENGINE.name.upper().strip()}"))
    print(figlet.renderText(f"With:  {Config().BROWSER_NAME.name.upper()}"))
    print(figlet.renderText(f"Env :  {Config().environment.upper()}"))
    print(figlet.renderText("For  :  EPAM"))


# Provides a shared Playwright instance for the test session.
@pytest.fixture(scope="session")
def playwright_inst():
    with sync_playwright() as playwright:
        yield playwright


# Initializes the test context and handles browser cleanup after each test.
@pytest.fixture(autouse=True)
def setup_test(request, playwright_inst):
    context = TestContext.init(request.node.name)
    context.playwright = playwright_inst

    print("============================ TEST STARTED ============================")

    yield context

    TestContext.close_all_browser()
    TestContext.remove()
