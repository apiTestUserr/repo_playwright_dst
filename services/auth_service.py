from typing import Dict, Any
from playwright.sync_api import APIRequestContext
from .base_service import BaseService

class AuthService(BaseService):
    def __init__(self, api: APIRequestContext, base_url: str, endpoints: Dict[str, str], default_headers: Dict[str, str]):
        super().__init__(api, base_url, default_headers)
        self.endpoints = endpoints

    def login(self, email: str, password: str) -> Dict[str, Any]:
        payload = {"userEmail": email, "userPassword": password}
        resp = self.post(self.endpoints["login"], body=payload)
        print(resp.json())
        return {"response": resp, "body": resp.json()}
