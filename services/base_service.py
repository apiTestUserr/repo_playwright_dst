import json
from typing import Any, Dict, Optional
from playwright.sync_api import APIRequestContext, APIResponse

class BaseService:
    def __init__(self, api: APIRequestContext, base_url: str, default_headers: Optional[Dict[str, str]] = None):
        self.api = api
        self.base_url = base_url.rstrip("/")
        self.default_headers = default_headers or {}

    def _url(self, path: str) -> str:
        # base_url already ends with '/', keep safe joining
        if path.startswith("http"):
            return path
        return self.base_url + (path if self.base_url.endswith("/") or path.startswith("/") else "/" + path)

    def _headers(self, headers: Optional[Dict[str, str]]) -> Dict[str, str]:
        merged = dict(self.default_headers)
        if headers:
            merged.update(headers)
        return merged

    def get(self, path: str, headers: Optional[Dict[str, str]] = None, params: Optional[Dict[str, Any]] = None) -> APIResponse:
        return self.api.get(self._url(path), headers=self._headers(headers), params=params)

    def post(self, path: str, body: Optional[Dict[str, Any]] = None, headers: Optional[Dict[str, str]] = None) -> APIResponse:
        data = json.dumps(body) if body is not None else None
        return self.api.post(self._url(path), headers=self._headers(headers), data=data)

    def delete(self, path: str, headers: Optional[Dict[str, str]] = None) -> APIResponse:
        return self.api.delete(self._url(path), headers=self._headers(headers))

    @staticmethod
    def assert_status(resp: APIResponse, expected: int) -> None:
        if resp.status != expected:
            raise AssertionError(f"Expected {expected} but got {resp.status}. Body: {resp.text()}")
