from unittest.mock import patch

from fastapi.testclient import TestClient
from main import app
from llm import LLMError
client = TestClient(app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}


def test_create_item():
    response = client.post(
        "/items/",
        json={
            "name": "banana",
            "price": 5.2,
            "quantity": 3,
            "description": "yellow banana"
        }
    )

    assert response.status_code == 200

    data = response.json()
    assert data["name"] == "banana"
    assert data["price"] == 5.2
    assert data["quantity"] == 3
    assert data["description"] == "yellow banana"
    assert "id" in data


def test_read_items():
    response = client.get("/items/")
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, list)



def test_read_item_by_id_found():
    create_response = client.post(
        "/items/",
        json={
            "name": "orange",
            "price": 6.5,
            "quantity": 4,
            "description": "sweet orange"
        }
    )

    assert create_response.status_code == 200
    created_item = create_response.json()
    item_id = created_item["id"]

    response = client.get(f"/items/{item_id}")

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == item_id
    assert data["name"] == "orange"
    assert data["price"] == 6.5
    assert data["quantity"] == 4
    assert data["description"] == "sweet orange"


def test_read_item_by_id_not_found():
    response = client.get("/items/999999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Item not found"}

def test_patch_item_partial_update():
    create_response = client.post(
        "/items/",
        json={
            "name": "grape",
            "price": 12.5,
            "quantity": 6,
            "description": "purple grape"
        }
    )

    assert create_response.status_code == 200
    created_item = create_response.json()
    item_id = created_item["id"]

    patch_response = client.patch(
        f"/items/{item_id}",
        json={
            "price": 99.9
        }
    )

    assert patch_response.status_code == 200
    data = patch_response.json()
    assert data["id"] == item_id
    assert data["name"] == "grape"
    assert data["price"] == 99.9
    assert data["quantity"] == 6
    assert data["description"] == "purple grape"


def test_patch_item_invalid_input():
    create_response = client.post(
        "/items/",
        json={
            "name": "melon",
            "price": 20,
            "quantity": 2,
            "description": "big melon"
        }
    )

    assert create_response.status_code == 200
    created_item = create_response.json()
    item_id = created_item["id"]

    patch_response = client.patch(
        f"/items/{item_id}",
        json={
            "price": -1
        }
    )

    assert patch_response.status_code == 422



def test_chat_success():
    with patch("main.chat_with_deepseek", return_value="这是模拟回复"):
        response = client.post(
            "/chat",
            json={"message": "你好"}
        )

    assert response.status_code == 200
    assert response.json() == {"reply": "这是模拟回复"}

def test_chat_llm_error():
    with patch("main.chat_with_deepseek", side_effect=LLMError("模拟模型调用失败")):
        response = client.post(
            "/chat",
            json={"message": "你好"}
        )

    assert response.status_code == 502
    assert response.json() == {"detail": "模拟模型调用失败"}

def test_chat_invalid_input():
    response = client.post(
        "/chat",
        json={"message": ""}
    )

    assert response.status_code == 422