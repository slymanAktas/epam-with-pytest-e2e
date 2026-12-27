from datetime import datetime
from pathlib import Path

import allure


class TestArtifactManager:

    @staticmethod
    def attach_failure_screenshots(item, context):
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")

        for visitor in context.visitor_list:
            for browser in visitor.browser_list:
                try:
                    screenshot_dir = Path("artifacts/screenshots")
                    screenshot_dir.mkdir(parents=True, exist_ok=True)

                    screenshot_path = screenshot_dir / f"{item.name}_{timestamp}.png"
                    browser.take_screenshot(screenshot_path)

                    allure.attach.file(
                        str(screenshot_path),
                        name=f"Screenshot - {item.name}",
                        attachment_type=allure.attachment_type.PNG
                    )

                except Exception as error:
                    print(f"Screenshot attachment failed: {error}")

    @staticmethod
    def attach_failed_playwright_trace_log(item, context):
        for visitor in context.visitor_list:
            for browser in visitor.browser_list:
                trace_path = getattr(browser, "trace_path", None)

                if not trace_path:
                    continue

                trace_path = Path(trace_path)

                if not trace_path.exists():
                    continue

                try:
                    allure.attach.file(
                        str(trace_path),
                        name=f"Playwright Trace - {item.name}",
                        attachment_type=allure.attachment_type.ZIP
                    )

                except Exception as error:
                    print(f"Playwright trace attachment failed: {error}")
