import pytest

from utils.api_client import ApiClient
from utils.test_data import generate_email, generate_password
from utils.webdriver_factory import WebDriverFactory


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    driver = WebDriverFactory.get_driver(request.param)
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def user():
    api = ApiClient()
    email = generate_email()
    password = generate_password()

    response = api.create_user(email, password)
    access_token = None

    if response.status_code == 200 and response.json().get("success") is True:
        access_token = response.json().get("accessToken")

    yield {"email": email, "password": password, "access_token": access_token}

    if access_token:
        api.delete_user(access_token)