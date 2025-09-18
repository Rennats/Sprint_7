# tests/test_create_courier.py
import allure
import pytest
from src.config import Api_Urls
from src.helpers import generate_courier_data
from src.http_client import HttpMethods


@allure.title("Тест: курьера можно создать; успешный запрос возвращает сообщение 'ok':true")
def test_create_courier_success(http_client):
    with allure.step("Генерируем данные для нового курьера"):
        payload = generate_courier_data()

    with allure.step("Отправляем POST-запрос на создание курьера"):
        response = http_client.send_request(
            method = HttpMethods.POST.value,
            endpoint = Api_Urls.CREATE_COURIER,
            data = payload
        )

    with allure.step("Проверяем, что сервер вернул код 201 и тело ответа 'ok':true"):
        assert response.status_code == 201, f"Ожидался код ответа 201, получен {response.status_code} - '{response.text}'"
        assert response.json() == {"ok": True}, f"Сервер не вернул тело ответа 'ok':true"


@allure.title("Тест: нельзя создать двух одинаковых курьеров")
def test_create_duplicate_courier(http_client):
    with allure.step("Генерируем данные для нового курьера"):
        payload = generate_courier_data()

    with allure.step(f"Создаём первого курьера с данными {payload}"):
        response1 = http_client.send_request(
            method = HttpMethods.POST.value,
            endpoint = Api_Urls.CREATE_COURIER,
            data = payload
        )
    assert response1.status_code == 201, f"Ошибка создания курьера: {response1.text}"

    with allure.step("Пытаемся создать второго курьера с теми же данными"):
        response2 = http_client.send_request(
            method = HttpMethods.POST.value,
            endpoint = Api_Urls.CREATE_COURIER,
            data = payload
        )

    with allure.step("Проверяем, что сервер вернул код ответа 409 и сообщение о том, что логин уже используется"):
        assert response2.status_code == 409, f"Ожидался код ответа 409, получен {response2.status_code} - '{response2.text}'"
        assert "Этот логин уже используется" in response2.json().get("message", "")


@allure.title("Тест: если создать пользователя с логином, который уже есть, возвращается ошибка")
def test_create_courier_with_existing_login(http_client):
    with allure.step("Генерируем данные для нового курьера"):
        payload1 = generate_courier_data()

    with allure.step(f"Создаём первого курьера с данными {payload1}"):
        response1 = http_client.send_request(
            method = HttpMethods.POST.value,
            endpoint = Api_Urls.CREATE_COURIER,
            data = payload1
        )
        assert response1.status_code == 201

    with allure.step("Генерируем данные второго курьера с логином первого курьера"):
        payload2 = generate_courier_data()
        payload2["login"] = payload1["login"]

    with allure.step(f"Пытаемся создать второго курьера с данными {payload2}"):
        response2 = http_client.send_request(
            method = HttpMethods.POST.value,
            endpoint = Api_Urls.CREATE_COURIER,
            data = payload2
        )

    with allure.step("Проверяем, что сервер вернул код ответа 409 и сообщение о том, что логин уже используется"):
        assert response2.status_code == 409, f"Ожидался код ответа 409, получен {response2.status_code} - '{response2.text}'"
        assert "Этот логин уже используется" in response2.json().get("message", "")


@allure.title("Тест: чтобы создать курьера, нужно передать в ручку все обязательные поля; " \
              "если одного из полей нет, запрос возвращает ошибку;")
@pytest.mark.parametrize("missing_field", ["login", "password"])
def test_create_courier_missing_required_fields(http_client, missing_field):
    with allure.step("Генерируем данные для нового курьера"):
        payload = generate_courier_data()

    with allure.step(f"Очищаем поле '{missing_field}'"):
        payload[missing_field] = ''

    with allure.step(f"Отправляем запрос на создание курьера с неполными данными {payload}"):
        response = http_client.send_request(
            method = HttpMethods.POST.value,
            endpoint = Api_Urls.CREATE_COURIER,
            data = payload
        )

    with allure.step("Проверяем, что сервер вернул код ответа 400 и сообщение о недостаточности данных для создания учетной записи"):
        assert response.status_code == 400, f"Ожидался код ответа 400, получен {response.status_code} - '{response.text}'"
        assert "Недостаточно данных для создания учетной записи" in response.json().get("message", "")
