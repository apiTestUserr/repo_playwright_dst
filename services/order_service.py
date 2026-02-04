from typing import Dict, Any
from playwright.sync_api import APIRequestContext
from .base_service import BaseService

class OrderService(BaseService):
    def __init__(self, api: APIRequestContext, base_url: str, endpoints: Dict[str, str], default_headers: Dict[str, str]):
        super().__init__(api, base_url, default_headers)
        self.endpoints = endpoints

    def create_order(self, order_payload: Dict[str, Any], auth_headers: Dict[str, str]) -> Dict[str, Any]:
        resp = self.post(self.endpoints["create_order"], body=order_payload, headers=auth_headers)
        return {"response": resp, "body": resp.json()}

    def get_orders_for_customer(self, user_id: str, auth_headers: Dict[str, str]) -> Dict[str, Any]:
        path = self.endpoints["get_orders_for_customer"].format(userId=user_id)
        resp = self.get(path, headers=auth_headers)
        return {"response": resp, "body": resp.json()}

    def delete_order(self, order_id: str, auth_headers: Dict[str, str]) -> Dict[str, Any]:
        path = self.endpoints["delete_order"].format(orderId=order_id)
        resp = self.delete(path, headers=auth_headers)
        body = resp.json() if "application/json" in (resp.headers.get("content-type","")) else {}
        return {"response": resp, "body": body}
