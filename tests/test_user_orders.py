import allure

from constants import APIEndpoints, ErrorMessages, Ingredients
from utils.api_client import APIClient


@allure.epic("API Stellar Burgers")
@allure.feature("Получение заказов пользователя")
class TestUserOrders:
    @allure.story("Получение заказов авторизованным пользователем")
    @allure.title("Успешное получение списка заказов пользователя")
    def test_get_user_orders_with_auth(self, test_user):
        APIClient.post(
            APIEndpoints.ORDERS,
            {"ingredients": Ingredients.VALID},
            headers={"Authorization": test_user["token"]},
        )

        with allure.step("Отправка GET-запроса на получение заказов"):
            response = APIClient.get(
                APIEndpoints.ORDERS,
                headers={"Authorization": test_user["token"]},
            )

        with allure.step("Проверка кода ответа 200"):
            assert response.status_code == 200

        body = response.json()
        with allure.step("Проверка тела ответа"):
            assert body.get("success") is True
            assert "orders" in body
            assert isinstance(body["orders"], list)
            assert "total" in body
            assert "totalToday" in body

    @allure.story("Получение заказов неавторизованным пользователем")
    @allure.title("Попытка получения заказов без авторизации")
    def test_get_user_orders_without_auth(self):
        with allure.step("Отправка GET-запроса без заголовка Authorization"):
            response = APIClient.get(APIEndpoints.ORDERS)

        with allure.step("Проверка кода ответа 401"):
            assert response.status_code == 401

        with allure.step("Проверка сообщения об ошибке"):
            assert response.json() == ErrorMessages.UNAUTHORIZED