import requests


class ApiClient:
    BASE_URL = "https://stellarburgers.education-services.ru/api"

    def create_user(self, email: str, password: str, name: str = "Test"):
        payload = {"email": email, "password": password, "name": name}
        return requests.post(f"{self.BASE_URL}/auth/register", json=payload)

    def login_user(self, email: str, password: str):
        payload = {"email": email, "password": password}
        return requests.post(f"{self.BASE_URL}/auth/login", json=payload)

    def delete_user(self, access_token: str):
        headers = {"Authorization": access_token}
        return requests.delete(f"{self.BASE_URL}/auth/user", headers=headers)
 