import requests
from datetime import datetime
from lib.base_case import BaseCase
from lib.assertions import Assertions

class TestUserRegister(BaseCase):
    def setup(self):
        base_part = "learnqa"
        domain= "example.com"
        random_part = datetime.now().strftime("%m%d%Y%H%M%S")
        self.email = f"{base_part}{random_part}@{domain}"

    def test_register_user_successfully(self):
        data = {
            "password": "123",
            "username": "learnqa",
            "firstname": "learnqa",
            "lastname": "learnqa",
            "email": self.email,
        }
        response = requests.post("https://playground.learnqa.ru/api/user/", data=data)
        Assertions.assert_code_status(response, 200)
        Assertions.assert_json_has_key(response, "id")

    def test_create_user_with_existing_email(self):
        email = "vinkotov@example.com"
        data = {
            "password": "123",
            "username": "learnqa",
            "firstname": "learnqa",
            "lastname": "learnqa",
            "email": email,
        }

        response = requests.post("https://playground.learnqa.ru/api/user/", data=data)

        Assertions.assert_code_status(response, 400)
        assert response.content.decode("utf-8") == f"User with email {email} already exists.", f"Unexpected status content: {response.content}"