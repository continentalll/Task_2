import allure
import pytest

from constants import APIEndpoints, ErrorMessages
from utils.api_client import APIClient
from utils.data_generator import random_string


@allure.epic("API Stellar Burgers")
@allure.feature("Изменение данных пользователя")
class TestUserUpdate:
    @allure.story("Изменение данных с авторизацией")
    @allure.title("Успешное изменение поля «{field}» с авторизацией")
    @pytest.mark.parametrize(
        "field, new_value",
        [
            ("email", f"{random_string()}@new.example.com"),
            ("name", f"UpdatedName_{random_string(4)}"),
            ("password", random_string(12)),
        ],
    )
    def test_update_user_field_with_auth(self, test_user, field, new_value):
        headers = {
            "Authorization": test_user["token"],
            "Content-Type": "application/json",
        }

        with allure.step(f"Отправка PATCH-запроса на изменение поля «{field}»"):
            response = APIClient.patch(
                APIEndpoints.USER,
                {field: new_value},
                headers=headers,
            )

        with allure.step("Проверка кода ответа 200"):
            assert response.status_code == 200

        body = response.json()
        with allure.step("Проверка успешности операции"):
            assert body.get("success") is True

        if field == "password":
            with allure.step("Проверка входа с новым паролем"):
                login_response = APIClient.post(
                    APIEndpoints.LOGIN,
                    {"email": test_user["email"], "password": new_value},
                )
                assert login_response.status_code == 200
        else:
            with allure.step(f"Проверка, что поле «{field}» изменилось"):
                assert body["user"][field] == new_value

    @allure.story("Изменение данных без авторизации")
    @allure.title("Попытка изменения поля «{field}» без авторизации")
    @pytest.mark.parametrize(
        "field, new_value",
        [
            ("email", "unauthorized@example.com"),
            ("name", "UnauthorizedName"),
            ("password", "unauthorized_pass"),
        ],
    )
    def test_update_user_field_without_auth(self, field, new_value):
        with allure.step("Отправка PATCH-запроса без заголовка Authorization"):
            response = APIClient.patch(
                APIEndpoints.USER,
                {field: new_value},
            )

        with allure.step("Проверка кода ответа 401"):
            assert response.status_code == 401

        with allure.step("Проверка сообщения об ошибке"):
            assert response.json() == ErrorMessages.UNAUTHORIZED