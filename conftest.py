# conftest.py
import pytest
import allure
from src.config import BASE_URL, Api_Urls
from src.http_client import HttpClient, HttpMethods
from src.helpers import generate_courier_data

@pytest.fixture(scope="session")
def http_client():
    return HttpClient(BASE_URL)

@pytest.fixture(scope="function")
def courier_data(http_client):
    with allure.step("Создаём данные нового курьера"):
        payload = generate_courier_data()

    with allure.step("Отправляем запрос на создание курьера"):
        response = http_client.send_request(
            method = HttpMethods.POST.value,
            endpoint = Api_Urls.CREATE_COURIER,
            data = payload
        )
        assert response.status_code == 201, f"Не удалось создать курьера: {response.text}"

    yield payload
