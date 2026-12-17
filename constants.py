class APIEndpoints:
    BASE_URL = "https://qa-stellarburgers.education-services.ru/api"
    REGISTER = "/auth/register"
    LOGIN = "/auth/login"
    USER = "/auth/user"
    ORDERS = "/orders"
    INGREDIENTS = "/ingredients"


class Ingredients:
    VALID = [
        "691577430cc94f001a65b859",
        "691577430cc94f001a65b864",
    ]
    EMPTY = []
    INVALID = ["000000000000000000000000"]


class ErrorMessages:
    NO_INGREDIENTS = {
        "success": False,
        "message": "Ingredient ids must be provided",
    }
    INVALID_CREDENTIALS = {
        "success": False,
        "message": "email or password are incorrect",
    }
    USER_EXISTS = {
        "success": False,
        "message": "User already exists",
    }
    REQUIRED_FIELDS = {
        "success": False,
        "message": "Email, password and name are required fields",
    }
    UNAUTHORIZED = {
        "success": False,
        "message": "You should be authorised",
    }