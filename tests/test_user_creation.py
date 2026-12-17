import allure
import pytest

from constants import APIEndpoints, ErrorMessages
from utils.api_client import APIClient
from utils.data_generator import generate_user


@allure.epic("API Stellar Burgers")
@allure.feature("Создание пользователя")
class TestUserCreation:
    @allure.story("Создание уникального пользователя")
    @allure.title("Успешная регистрация нового пользователя")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_unique_user(self):
        user_data = generate_user()

        with allure.step("Отправка POST-запроса на регистрацию"):
            response = APIClient.post(APIEndpoints.REGISTER, user_data)

        with allure.step("Проверка кода ответа 200"):
            assert response.status_code == 200, (
                f"Ожидался 200, получен {response.status_code}: {response.text}"
            )

        body = response.json()
        with allure.step("Проверка тела ответа"):
            assert body.get("success") is True
            assert "accessToken" in body
            assert "refreshToken" in body
            assert body["user"]["email"] == user_data["email"]
            assert body["user"]["name"] == user_data["name"]

        APIClient.delete(
            APIEndpoints.USER,
            headers={"Authorization": body["accessToken"]},
        )

    @allure.story("Создание уже зарегистрированного пользователя")
    @allure.title("Регистрация с существующим email")
    def test_create_existing_user(self, test_user):
        with allure.step("Повторная отправка данных уже существующего пользователя"):
            response = APIClient.post(
                APIEndpoints.REGISTER,
                {
                    "email": test_user["email"],
                    "password": test_user["password"],
                    "name": test_user["name"],
                },
            )

        with allure.step("Проверка кода ответа 403"):
            assert response.status_code == 403

        with allure.step("Проверка сообщения об ошибке"):
            assert response.json() == ErrorMessages.USER_EXISTS

    @allure.story("Создание пользователя без обязательного поля")
    @allure.title("Регистрация без одного из обязательных полей")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_required_field(self, missing_field):
        user_data = generate_user()
        user_data.pop(missing_field)

        with allure.step(f"Отправка запроса без поля «{missing_field}»"):
            response = APIClient.post(APIEndpoints.REGISTER, user_data)

        with allure.step("Проверка кода ответа 403"):
            assert response.status_code == 403

        with allure.step("Проверка сообщения об ошибке"):
            assert response.json() == ErrorMessages.REQUIRED_FIELDS