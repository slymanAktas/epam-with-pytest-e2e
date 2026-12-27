from clients.api_clients.api_client import ApiClient
from clients.api_clients.playwright_client import PlaywrightApiClient
from clients.api_clients.requests_client import RequestsApiClient
from config import Config
from enums.client_types import ApiClientTypes


class ApiClientFactory:

    @staticmethod
    def init_from(config: Config) -> ApiClient:
        match config.API_CLIENT:
            case ApiClientTypes.PLAYWRIGHT_CLIENT:
                return PlaywrightApiClient(config)
            case ApiClientTypes.REQUESTS_CLIENT:
                return RequestsApiClient(config)
            case _:
                raise ValueError(f"Unsupported api client: {config.API_CLIENT}")
