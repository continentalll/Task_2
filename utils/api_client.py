import requests
from constants import APIEndpoints


class APIClient:
    @staticmethod
    def get(endpoint: str, headers: dict | None = None) -> requests.Response:
        return requests.get(
            f"{APIEndpoints.BASE_URL}{endpoint}",
            headers=headers,
        )

    @staticmethod
    def post(endpoint: str, data: dict | None = None, headers: dict | None = None) -> requests.Response:
        return requests.post(
            f"{APIEndpoints.BASE_URL}{endpoint}",
            json=data,
            headers=headers,
        )

    @staticmethod
    def patch(endpoint: str, data: dict | None = None, headers: dict | None = None) -> requests.Response:
        return requests.patch(
            f"{APIEndpoints.BASE_URL}{endpoint}",
            json=data,
            headers=headers,
        )

    @staticmethod
    def delete(endpoint: str, headers: dict | None = None) -> requests.Response:
        return requests.delete(
            f"{APIEndpoints.BASE_URL}{endpoint}",
            headers=headers,
        )