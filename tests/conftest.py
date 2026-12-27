import os
from pathlib import Path

import allure
import pytest
from playwright.sync_api import sync_playwright
from pyfiglet import Figlet
from config import Config
from context import TestContext


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


def pytest_addoption(parser):
    parser.addoption(
        "--env",
        action="store",
        default="dev",
        help="Environment: dev or test"
    )


def pytest_configure(config):
    os.environ["ENV"] = config.getoption("--env")


def pytest_sessionstart(session):
    figlet = Figlet(width=200)
    print(figlet.renderText(f"Via :  {Config().ENGINE.name.upper().strip()}"))
    print(figlet.renderText(f"With:  {Config().BROWSER_NAME.name.upper()}"))
    print(figlet.renderText(f"Env :  {Config().environment.upper()}"))
    print(figlet.renderText("For  :  EPAM"))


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
        report = getattr(request.node, "rep_call", None)
        if report and report.failed:
            _attach_playwright_traces(request, context)

    finally:
        TestContext.close_all_browser()
        TestContext.remove()

def _attach_playwright_traces(request, context):
    trace_dir = Path("artifacts/traces")
    trace_dir.mkdir(parents=True, exist_ok=True)

    worker_id = getattr(request.config, "workerinput", {}).get("workerid", "master")
    test_name = request.node.name

    for visitor in context.visitor_list:
        for browser in visitor.browser_list:
            if not getattr(browser, "tracing_started", False) or browser.context is None:
                continue

            trace_path = trace_dir / f"{worker_id}-{test_name}.zip"
            browser.context.tracing.stop(path=str(trace_path))
            browser.tracing_started = False
            allure.attach.file(str(trace_path),name=f"Playwright Trace - {test_name}",attachment_type=allure.attachment_type.ZIP)
