import requests
import json

class APIClient:
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.session = requests.Session() # 使用 Session 可以保持会话和连接池

    def _send_request(self, method: str, endpoint: str, **kwargs):
        """发送 HTTP 请求的通用方法。"""
        url = f"{self.base_url}/{endpoint}"
        print(f"Sending {method} request to: {url}") # 打印请求信息
        response = self.session.request(method, url, **kwargs)
        response.raise_for_status() # 如果状态码不是 2xx，则抛出 HTTPError
        return response

    def get(self, endpoint: str, params: dict = None, headers: dict = None):
        """发送 GET 请求。"""
        return self._send_request("GET", endpoint, params=params, headers=headers)

    def post(self, endpoint: str, data=None, json_data=None, headers: dict = None):
        """发送 POST 请求。"""
        return self._send_request("POST", endpoint, data=data, json=json_data, headers=headers)

    def put(self, endpoint: str, data=None, json_data=None, headers: dict = None):
        """发送 PUT 请求。"""
        return self._send_request("PUT", endpoint, data=data, json=json_data, headers=headers)

    def delete(self, endpoint: str, params: dict = None, headers: dict = None):
        """发送 DELETE 请求。"""
        return self._send_request("DELETE", endpoint, params=params, headers=headers)

    # 可以根据需要添加更多方法，例如处理认证 token 等
