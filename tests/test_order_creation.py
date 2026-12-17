import allure
import pytest

from constants import APIEndpoints, ErrorMessages, Ingredients
from utils.api_client import APIClient


@allure.epic("API Stellar Burgers")
@allure.feature("Создание заказа")
class TestOrderCreation:
    @allure.story("Создание заказа с авторизацией и ингредиентами")
    @allure.title("Успешное создание заказа авторизованным пользователем")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_order_with_auth_and_ingredients(self, test_user):
        headers = {"Authorization": test_user["token"]}

        with allure.step("Отправка POST-запроса на создание заказа"):
            response = APIClient.post(
                APIEndpoints.ORDERS,
                {"ingredients": Ingredients.VALID},
                headers=headers,
            )

        with allure.step("Проверка кода ответа 200"):
            assert response.status_code == 200

        body = response.json()
        with allure.step("Проверка тела ответа"):
            assert body.get("success") is True
            assert "name" in body
            assert "order" in body and "number" in body["order"]

    @allure.story("Создание заказа без авторизации")
    @allure.title("Создание заказа неавторизованным пользователем")
    @pytest.mark.xfail(
    reason="На стенде qa-stellarburgers создание заказа без авторизации возвращает 200, хотя документация требует 401")
    def test_create_order_without_auth(self):
        with allure.step("Отправка POST-запроса без заголовка Authorization"):
            response = APIClient.post(
                APIEndpoints.ORDERS,
                {"ingredients": Ingredients.VALID},
            )

        with allure.step("Проверка кода ответа 401"):
            assert response.status_code == 401

        with allure.step("Проверка сообщения об ошибке"):
            assert response.json() == ErrorMessages.UNAUTHORIZED

    @allure.story("Создание заказа без ингредиентов")
    @allure.title("Создание заказа с пустым списком ингредиентов")
    @pytest.mark.parametrize("with_auth", [True, False])
    def test_create_order_without_ingredients(self, test_user, with_auth):
        headers = {"Authorization": test_user["token"]} if with_auth else None

        with allure.step("Отправка POST-запроса с пустым массивом ingredients"):
            response = APIClient.post(
                APIEndpoints.ORDERS,
                {"ingredients": Ingredients.EMPTY},
                headers=headers,
            )

        with allure.step("Проверка кода ответа 400"):
            assert response.status_code == 400

        with allure.step("Проверка сообщения об ошибке"):
            assert response.json() == ErrorMessages.NO_INGREDIENTS

    @allure.story("Создание заказа с неверным хешем ингредиентов")
    @allure.title("Создание заказа с невалидными ID ингредиентов")
    @pytest.mark.xfail(
    reason="На стенде qa-stellarburgers невалидные ID ингредиентов возвращают 400, а не 500, как указано в документации")
    @pytest.mark.parametrize("with_auth", [True, False])
    def test_create_order_with_invalid_ingredients(self, test_user, with_auth):
        headers = {"Authorization": test_user["token"]} if with_auth else None

        with allure.step("Отправка POST-запроса с невалидными ID ингредиентов"):
            response = APIClient.post(
                APIEndpoints.ORDERS,
                {"ingredients": Ingredients.INVALID},
                headers=headers,
            )

        with allure.step("Проверка кода ответа 500"):
            assert response.status_code == 500

        with allure.step("Проверка, что тело ответа содержит ошибку сервера"):
            assert "Internal Server Error" in response.text