from typing import Dict, Any
from playwright.sync_api import APIRequestContext
from .base_service import BaseService

class ProductService(BaseService):
    def __init__(self, api: APIRequestContext, base_url: str, endpoints: Dict[str, str], default_headers: Dict[str, str]):
        super().__init__(api, base_url, default_headers)
        self.endpoints = endpoints

    def get_all_products(self, auth_headers: Dict[str, str]) -> Dict[str, Any]:
        # Original API uses POST without body
        resp = self.post(self.endpoints["all_products"], body=None, headers=auth_headers)
        return {"response": resp, "body": resp.json()}
