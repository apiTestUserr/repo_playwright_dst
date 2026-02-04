from typing import Dict, Any
from playwright.sync_api import APIRequestContext
from .base_service import BaseService

class CartService(BaseService):
    def __init__(self, api: APIRequestContext, base_url: str, endpoints: Dict[str, str], default_headers: Dict[str, str]):
        super().__init__(api, base_url, default_headers)
        self.endpoints = endpoints

    def add_to_cart(self, user_id: str, product: Dict[str, Any], auth_headers: Dict[str, str]) -> Dict[str, Any]:
        payload = {"_id": user_id, "product": product}
        resp = self.post(self.endpoints["add_to_cart"], body=payload, headers=auth_headers)
        return {"response": resp, "body": resp.json()}

