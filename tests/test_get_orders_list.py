# tests/test_get_orders_list.py
import allure
import json
from src.config import Api_Urls
from src.data import METRO_TEMPLATE
from src.http_client import HttpMethods


@allure.title("Тест: Получение списка заказов без параметров")
def test_get_all_orders_list(http_client):
    with allure.step("Отправляем GET-запрос на получение списка заказов без параметров"):
        response = http_client.send_request(
            method = HttpMethods.GET.value,
            endpoint = Api_Urls.GET_ORDERS
        )

    # Проверяем успешный статус запроса списка заказов
    assert response.status_code == 200, f"Ожидался код ответа 200, получен {response.status_code} - '{response.text}'"

    # Проверяем наличие поля 'orders' в ответе
    with allure.step("Проверяем наличие поля 'orders' в теле ответа"):
        assert "orders" in response.json(), "В теле ответа отсутствует 'orders'"
        orders = response.json().get("orders", [])
        orders_count = len(orders)
        # Выводим количество полученных заказов в отчёт Allure
        with allure.step(f"Получено {orders_count} заказов"):
            pass
        # Проверяем, что вернулся хотя бы один заказ
        assert orders_count >= 1, f"Ожидался хотя бы 1 заказ, получено 0"


@allure.title(f"Тест: Получение списка заказов возле следующих станций метро: {METRO_TEMPLATE}")
def test_get_orders_list_near_metro(http_client):
    with allure.step("Отправляем GET-запрос на получение списка заказов возле указанных станций метро"):
        response = http_client.send_request(
            method = HttpMethods.GET.value,
            endpoint = Api_Urls.GET_ORDERS,
            params = json.dumps({"nearestStation": METRO_TEMPLATE})
        )

    # Проверяем успешный статус запроса списка заказов
    assert response.status_code == 200, f"Ожидался код ответа 200, получен {response.status_code} - '{response.text}'"

    # Проверяем наличие поля 'orders' в ответе
    with allure.step("Проверяем наличие поля 'orders' в теле ответа"):
        assert "orders" in response.json(), "В теле ответа отсутствует 'orders'"
        orders = response.json().get("orders", [])
        orders_count = len(orders)
        # Выводим количество полученных заказов в отчёт Allure
        with allure.step(f"Получено {orders_count} заказов"):
            pass
        # Проверяем, что вернулся хотя бы один заказ
        assert orders_count >= 1, f"Ожидался хотя бы 1 заказ, получено 0"
