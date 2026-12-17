import allure

from constants import APIEndpoints, ErrorMessages
from utils.api_client import APIClient


@allure.epic("API Stellar Burgers")
@allure.feature("Авторизация")
class TestUserLogin:
    @allure.story("Логин под существующим пользователем")
    @allure.title("Успешный вход с валидными учётными данными")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_existing_user(self, test_user):
        with allure.step("Отправка POST-запроса на логин"):
            response = APIClient.post(
                APIEndpoints.LOGIN,
                {
                    "email": test_user["email"],
                    "password": test_user["password"],
                },
            )

        with allure.step("Проверка кода ответа 200"):
            assert response.status_code == 200

        body = response.json()
        with allure.step("Проверка тела ответа"):
            assert body.get("success") is True
            assert "accessToken" in body
            assert body["user"]["email"] == test_user["email"]
            assert body["user"]["name"] == test_user["name"]

    @allure.story("Логин с неверным логином и паролем")
    @allure.title("Попытка входа с неверными учётными данными")
    def test_login_invalid_credentials(self):
        with allure.step("Отправка запроса с несуществующими email и паролем"):
            response = APIClient.post(
                APIEndpoints.LOGIN,
                {
                    "email": "wrong_user@example.com",
                    "password": "wrong_password",
                },
            )

        with allure.step("Проверка кода ответа 401"):
            assert response.status_code == 401

        with allure.step("Проверка сообщения об ошибке"):
            assert response.json() == ErrorMessages.INVALID_CREDENTIALS