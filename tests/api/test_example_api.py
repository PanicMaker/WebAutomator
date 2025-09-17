import pytest
from utils.api_client import APIClient

# 示例 API 的基础 URL，请替换为您的实际 API 地址
# 这里使用一个公共的 JSONPlaceholder API 作为演示
BASE_API_URL = "https://jsonplaceholder.typicode.com"

@pytest.fixture(scope="session")
def api_client():
    """为 API 测试提供一个 APIClient 实例。"""
    return APIClient(base_url=BASE_API_URL)

def test_get_single_post(api_client):
    """测试获取单个帖子 API。"""
    response = api_client.get("posts/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "title" in data
    assert "body" in data

def test_create_new_post(api_client):
    """测试创建新帖子 API。"""
    new_post_payload = {
        "title": "foo bar",
        "body": "baz qux",
        "userId": 1
    }
    response = api_client.post("posts", json_data=new_post_payload)
    assert response.status_code == 201 # 201 Created 表示资源创建成功
    data = response.json()
    assert data["title"] == new_post_payload["title"]
    assert data["body"] == new_post_payload["body"]
    assert data["userId"] == new_post_payload["userId"]
    assert "id" in data # 应该返回一个新创建的 ID

def test_get_all_posts(api_client):
    """测试获取所有帖子 API。"""
    response = api_client.get("posts")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list) # 应该返回一个列表
    assert len(data) > 0 # 列表不为空
    assert "id" in data[0]
    assert "title" in data[0]
