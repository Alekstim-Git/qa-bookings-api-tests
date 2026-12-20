import requests


class AuthApi:
    def __init__(self, base_url):
        self.base_url = base_url

    def login(self, credentials):
        url = f"{self.base_url}/api/auth/login"
        return requests.post(url, json=credentials, timeout=10)