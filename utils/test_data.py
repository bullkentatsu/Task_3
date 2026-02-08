import time


def generate_email() -> str:
    return f"test_{int(time.time())}@mail.ru"


def generate_password() -> str:
    return "Switch@123!"
