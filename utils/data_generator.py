import random
import string


def random_string(length: int = 10) -> str:
    return "".join(random.choices(string.ascii_lowercase + string.digits, k=length))


def generate_user() -> dict:
    return {
        "email": f"{random_string()}@example.com",
        "password": random_string(),
        "name": random_string(5),
    }