
import os
from pathlib import Path

import allure
import pytest
from playwright.sync_api import sync_playwright
from pyfiglet import Figlet
from config import Config
from context import TestContext


# Captures pytest reports and collects failure artifacts immediately after test execution.
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)

    if report.when == "call" and report.failed:
        context = item.funcargs.get("setup_test")

        if context:
            _attach_failure_artifacts(item, context)


# Adds the environment command-line option.
def pytest_addoption(parser):
    parser.addoption(
        "--env",
        action="store",
        default="dev",
        help="Environment: dev or test"
    )


# Sets the selected environment as an environment variable.
def pytest_configure(config):
    os.environ["ENV"] = config.getoption("--env")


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


# Collects screenshots and traces from all browsers when a test fails.
def _attach_failure_artifacts(item, context):
    worker_id = getattr(item.config, "workerinput", {}).get("workerid", "master")
    test_name = item.name

    for visitor_index, visitor in enumerate(context.visitor_list):
        for browser_index, browser in enumerate(visitor.browser_list):
            suffix = f"{visitor_index}-{browser_index}"

            _attach_screenshot(browser, worker_id, test_name, suffix)
            _attach_playwright_trace(browser, worker_id, test_name, suffix)


# Captures a browser screenshot and attaches it to the Allure report.
def _attach_screenshot(browser, worker_id, test_name, suffix):
    try:
        screenshot_dir = Path("artifacts/screenshots")
        screenshot_dir.mkdir(parents=True, exist_ok=True)

        screenshot_path = screenshot_dir / f"{worker_id}-{test_name}-{suffix}.png"

        browser.take_screenshot(screenshot_path)

        allure.attach.file(
            str(screenshot_path),
            name=f"Screenshot - {test_name}",
            attachment_type=allure.attachment_type.PNG
        )
    except Exception as error:
        print(f"Screenshot attachment failed: {error}")


# Stops Playwright tracing and attaches the trace ZIP to the Allure report.
def _attach_playwright_trace(browser, worker_id, test_name, suffix):
    browser_context = getattr(browser, "context", None)

    if not getattr(browser, "tracing_started", False) or browser_context is None:
        return

    try:
        trace_dir = Path("artifacts/traces")
        trace_dir.mkdir(parents=True, exist_ok=True)

        trace_path = trace_dir / f"{worker_id}-{test_name}-{suffix}.zip"

        browser_context.tracing.stop(path=str(trace_path))
        browser.tracing_started = False

        allure.attach.file(
            str(trace_path),
            name=f"Playwright Trace - {test_name}",
            attachment_type=allure.attachment_type.ZIP
        )
    except Exception as error:
        print(f"Playwright trace attachment failed: {error}")
