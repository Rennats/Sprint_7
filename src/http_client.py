# src/http_client.py

import json
import allure
import requests
from enum import Enum

class HttpMethods(Enum):
    GET = "GET"
    POST = "POST"
    PATCH = "PATCH"
    DELETE = "DELETE"
    PUT = "PUT"

class HttpClient:
    def __init__(self, base_url):
        self.base_url = base_url

    def send_request(self, method: HttpMethods, endpoint: str, **kwargs):
        url = f"{self.base_url}/{endpoint}"

        if "data" in kwargs and isinstance(kwargs["data"], (dict, list)):
            kwargs["data"] = json.dumps(kwargs["data"])
            if "headers" not in kwargs:
                kwargs["headers"] = {}
            kwargs["headers"]["Content-Type"] = "application/json"

        with allure.step(f"Отправка запроса {method} на {url}"):
            response = requests.request(method, url, **kwargs)

        return response