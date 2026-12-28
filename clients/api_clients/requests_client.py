import json
from urllib.parse import urljoin

import requests

from clients.api_clients.api_client import ApiClient
from clients.browsers.browser import Browser
from config import Config


class RequestsApiClient(ApiClient):
    def __init__(self, config: Config):
        super().__init__(config)
        self.api_client = None

    def start(self, browser: Browser = None):
        self.api_client = requests.Session()
        self.api_client.headers.update({"Content-Type": "application/json", 'accept': 'application/json'})
        self.api_client.verify = True
        return self

    def close(self):
        self.api_client.close()

    def get_request(self, endpoint: str, headers=None, params=None, what_i_am_doing=None):
        url = urljoin(self.config.BASE_URL, endpoint)
        return self.api_client.get(url, headers=headers, params=params)

    def post_request(self, endpoint: str, headers=None, body=None, what_i_am_doing=None):
        url = urljoin(self.config.BASE_URL, endpoint)
        self.log_request("POST", url, body, what_i_am_doing)
        response = self.api_client.post(url, headers=headers, json=body)
        self.log_response(response, what_i_am_doing)
        return response

    def put_request(self, endpoint: str, headers=None, body=None, what_i_am_doing=None):
        url = urljoin(self.config.BASE_URL, endpoint)
        self.log_request("GET", url, body, what_i_am_doing)
        response = self.api_client.put(url, headers=headers, json=body)
        self.log_response(response, what_i_am_doing)
        return response

    def fetch_request(self, endpoint: str, headers=None, params=None, body=None, what_i_am_doing=None):
        url = urljoin(self.config.BASE_URL, endpoint)
        self.log_request("FETCH", url, body, what_i_am_doing)
        response = self.api_client.request(url=url, headers=headers, params=params, json=body)
        self.log_response(response, what_i_am_doing)
        return response

    def delete_request(self, endpoint: str, headers=None, params=None, body=None, what_i_am_doing=None):
        url = urljoin(self.config.BASE_URL, endpoint)
        self.log_request("DELETE", url, body, what_i_am_doing)
        response = self.api_client.delete(url, headers=headers, params=params, json=body)
        self.log_response(response, what_i_am_doing)
        return response

    def status(self, response) -> bool:
        return response.status_code

    def is_ok(self, response) -> bool:
        return str(response.status_code).startswith("2")

    def log_request(self, method, url, body, what_i_am_doing):
        print(f"\n========== {what_i_am_doing} - REQUEST ==========")
        print(f"Method: {method}")
        print(f"URL: {url}")

        if body:
            print(f"Body:\n{json.dumps(body, indent=4, ensure_ascii=False)}")

        print("=================================")

    def log_response(self, response, what_i_am_doing):
        print(f"\n========== {what_i_am_doing} - RESPONSE ==========")
        print(f"Status Code: {response.status_code}")

        try:
            body = response.json()
            print(f"Body:\n{json.dumps(body, indent=4, ensure_ascii=False)}")
        except (ValueError, TypeError):
            print(f"Body:\n{response.text}")

        print("==================================")
