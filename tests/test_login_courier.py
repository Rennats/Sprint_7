# tests/test_login_courier.py
import allure
import pytest
from src.http_client import HttpMethods
from src.config import Api_Urls


@allure.title("Тест: курьер может авторизоваться; успешный запрос возвращает id")
def test_login_courier_success(courier_data, http_client):
    with allure.step("Подготавливаем данные для авторизации"):
        payload = {
            "login": courier_data["login"],
            "password": courier_data["password"]
        }

    with allure.step(f"Отправляем POST-запрос на авторизацию с данными {payload}"):
        response = http_client.send_request(
            method = HttpMethods.POST.value,
            endpoint = Api_Urls.LOGIN_COURIER,
            data = payload
        )

    with allure.step("Проверяем, что авторизация успешна и в ответе есть id курьера"):
        assert response.status_code == 200, f"Ожидался код ответа 200, получен {response.status_code} - '{response.text}'"
        assert "id" in response.json(), "В теле ответа отсутствует id курьера"


@allure.title("Тест: для авторизации нужно передать все обязательные поля; " \
    "если какого-то поля нет, запрос возвращает ошибку")
@pytest.mark.parametrize("missing_field", ["login", "password"])
def test_login_missing_fields(courier_data, http_client, missing_field):
    with allure.step("Подготавливаем данные для авторизации"):
        payload = {
            "login": courier_data["login"],
            "password": courier_data["password"]
        }

    with allure.step(f"Очищаем поле '{missing_field}'"):
        payload[missing_field] = ''

    with allure.step(f"Отправляем запрос на авторизацию с неполными данными {payload}"):
        response = http_client.send_request(
        method = HttpMethods.POST.value,
        endpoint = Api_Urls.LOGIN_COURIER,
        data = payload
    )

    with allure.step("Проверяем, что сервер вернул код ответа 400 и сообщение о недостаточности данных"):
        assert response.status_code == 400, f"Ожидался код ответа 400, получен {response.status_code} - '{response.text}'"
        assert "Недостаточно данных для входа" in response.json().get("message", ""), \
            "Сообщение об ошибке не соответствует ожидаемому 'Недостаточно данных для входа'"


@allure.title("Тест: система вернёт ошибку, если неправильно указать логин или пароль")
@pytest.mark.parametrize("field,wrong_value", [
    ("login", "wrong_login_123"),
    ("password", "wrong_password_456")
])
def test_login_wrong_credentials(courier_data, http_client, field, wrong_value):
    with allure.step("Подготавливаем данные для авторизации"):
        payload = {
            "login": courier_data["login"],
            "password": courier_data["password"]
        }

    with allure.step(f"Подменяем поле '{field}' на неверное значение {wrong_value}"):
        payload[field] = wrong_value

    with allure.step(f"Отправляем запрос на авторизацию с неверными данными {payload}"):
        response = http_client.send_request(
            method = HttpMethods.POST.value,
            endpoint = Api_Urls.LOGIN_COURIER,
            data = payload
        )

    with allure.step("Проверяем, что сервер вернул код ответа 404 и сообщение 'Учетная запись не найдена'"):
        assert response.status_code == 404, f"Ожидался код ответа 404, получен {response.status_code}"
        assert "Учетная запись не найдена" in response.json().get("message", ""), \
            "Сообщение об ошибке не соответствует ожидаемому 'Учетная запись не найдена'"


@allure.title("Тест: если авторизоваться под несуществующим пользователем, запрос возвращает ошибку")
def test_login_nonexistent_user(http_client):
    with allure.step("Подготавливаем данные несуществующего пользователя для авторизации"):
        payload = {
            "login": "ghost123",
            "password": "nopassword"
        }

    with allure.step(f"Отправляем запрос на авторизацию с данными несуществующего пользователя {payload}"):
        response = http_client.send_request(
            method = HttpMethods.POST.value,
            endpoint = Api_Urls.LOGIN_COURIER,
            data = payload
        )

    with allure.step("Проверяем, что сервер вернул код ответа 404 и сообщение 'Учетная запись не найдена'"):
        assert response.status_code == 404, f"Ожидался код ответа 404, получен {response.status_code}"
        assert "Учетная запись не найдена" in response.json().get("message", ""), \
            "Сообщение об ошибке не соответствует ожидаемому 'Учетная запись не найдена'"
