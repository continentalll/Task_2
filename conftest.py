import os
import shutil

import pytest

from constants import APIEndpoints
from utils.api_client import APIClient
from utils.data_generator import generate_user


@pytest.fixture
def test_user():
    user_data = generate_user()
    response = APIClient.post(APIEndpoints.REGISTER, user_data)

    assert response.status_code == 200, "Не удалось создать тестового пользователя"

    json_data = response.json()
    user = {
        "email": user_data["email"],
        "password": user_data["password"],
        "name": user_data["name"],
        "token": json_data["accessToken"],
    }

    yield user

    APIClient.delete(
        APIEndpoints.USER,
        headers={"Authorization": user["token"]},
    )


def pytest_sessionstart(session):
    results_dir = "allure_results"
    if os.path.exists(results_dir):
        shutil.rmtree(results_dir)
    os.makedirs(results_dir, exist_ok=True)