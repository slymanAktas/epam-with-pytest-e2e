import json
from datetime import datetime
from pathlib import Path
from typing import Optional

from clients.api_clients.api_client import ApiClient
from clients.browsers.playwright_browser import PlaywrightBrowser
from config import Config
from context import TestContext


class PlaywrightApiClient(ApiClient):
    def __init__(self, config: Config):
        super().__init__(config)
        self.api_client = None
        self.tracing_started = False
        self.trace_path: Optional[Path] = None

    def start(self, playwright_browser: PlaywrightBrowser = None):
        if playwright_browser is None:
            self.api_client = TestContext.get().playwright.request.new_context(
                base_url=self.config.BASE_URL,
                extra_http_headers={"Content-Type": "application/json", 'accept': 'application/json'}
            )
        else:
            self.api_client = playwright_browser.context.request

        self.api_client.tracing.start()
        self.tracing_started = True
        return self

    def close(self):
        if self.tracing_started:
            trace_dir = Path("artifacts/traces")
            trace_dir.mkdir(parents=True, exist_ok=True)

            self.trace_path = trace_dir / f"{TestContext.get().scenario_name}_{datetime.now().strftime("%Y-%m-%d_%H-%M")}.zip"

            self.api_client.tracing.stop(path=str(self.trace_path))
            self.tracing_started = False

        self.api_client.dispose()

    def get_request(self, endpoint: str, headers=None, params=None, what_i_am_doing=None):
        self.log_request("GET", endpoint, params, what_i_am_doing)
        response = self.api_client.get(endpoint, headers=headers, params=params)
        self.log_response(response, what_i_am_doing)
        return response

    def post_request(self, endpoint: str, headers=None, body=None, what_i_am_doing=None):
        self.log_request("POST", endpoint, body, what_i_am_doing)
        response = self.api_client.post(endpoint, headers=headers, data=body)
        self.log_response(response, what_i_am_doing)
        return response

    def put_request(self, endpoint: str, headers=None, body=None, what_i_am_doing=None):
        self.log_request("PUT", endpoint, body, what_i_am_doing)
        response = self.api_client.put(endpoint, headers=headers, data=body)
        self.log_response(response, what_i_am_doing)
        return response

    def fetch_request(self, endpoint: str, headers=None, body=None, what_i_am_doing=None):
        self.log_request("FETCH", endpoint, body, what_i_am_doing)
        response = self.api_client.fetch(endpoint, headers=headers, data=body)
        self.log_response(response, what_i_am_doing)
        return response

    def delete_request(self, endpoint: str, headers=None, params=None, what_i_am_doing=None):
        self.log_request("DELETE", endpoint, params, what_i_am_doing)
        response = self.api_client.delete(endpoint, headers=headers, params=params)
        self.log_response(response, what_i_am_doing)
        return response

    def status(self, response) -> bool:
        return response.status

    def is_ok(self, response) -> bool:
        return str(response.status_text).startswith("2")

    def log_request(self, method, url, body, what_i_am_doing):
        print(f"\n========== {what_i_am_doing} - REQUEST ==========")
        print(f"Method: {method}")
        print(f"URL: {url}")

        if body:
            print(f"Body:\n{json.dumps(body, indent=4, ensure_ascii=False)}")

        print("=================================")

    def log_response(self, response, what_i_am_doing):
        print(f"\n========== {what_i_am_doing} - RESPONSE ==========")
        print(f"Status Code: {response.status}")

        try:
            body = response.json()
            print(f"Body:\n{json.dumps(body, indent=4, ensure_ascii=False)}")
        except (ValueError, TypeError):
            print(f"Body:\n{response.text()}")

        print("==================================")
