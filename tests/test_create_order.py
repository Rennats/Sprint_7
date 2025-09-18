# tests/test_create_order.py
import allure
import pytest
from src.config import Api_Urls
from src.data import ORDER_COLOR_VARIANTS, ORDER_TEMPLATE
from src.http_client import HttpMethods


@allure.title("Тест: Создание заказа с указанным цветом:")
@pytest.mark.parametrize("color", ORDER_COLOR_VARIANTS)
def test_create_order_with_color(http_client, color):

    with allure.step(f"Готовим данные для создания заказа с цветом {color}"):
        payload = ORDER_TEMPLATE.copy()
        payload["color"] = color

    with allure.step(f"Отправляем запрос на создание заказа с цветом {color}"):
        response = http_client.send_request(
            method = HttpMethods.POST.value,
            endpoint = Api_Urls.CREATE_ORDER,
            data = payload
        )
    with allure.step("Проверяем, что сервер вернул код ответа 201 и в теле ответа присутствует 'track'"):
        assert response.status_code == 201, f"Ожидался код ответа 201, получен {response.status_code} - '{response.text}'"
        assert "track" in response.json(), "В теле ответа отсутствует 'track'"
