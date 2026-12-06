import pytest
from fastapi import status


class TestCreateProduct:
    def test_create_product_success(self, client, sample_product):
        response = client.post("/products/", json=sample_product)
        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["name"] == sample_product["name"]
        assert data["description"] == sample_product["description"]
        assert data["price"] == sample_product["price"]
        assert data["quantity"] == sample_product["quantity"]
        assert "id" in data
        assert "created_at" in data

    def test_create_product_without_description(self, client):
        product = {"name": "No Description", "price": 10.0, "quantity": 5}
        response = client.post("/products/", json=product)
        assert response.status_code == status.HTTP_201_CREATED
        assert response.json()["description"] is None

    def test_create_product_invalid_price_zero(self, client, sample_product):
        sample_product["price"] = 0
        response = client.post("/products/", json=sample_product)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_create_product_invalid_price_negative(self, client, sample_product):
        sample_product["price"] = -5.0
        response = client.post("/products/", json=sample_product)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_create_product_invalid_quantity_negative(self, client, sample_product):
        sample_product["quantity"] = -1
        response = client.post("/products/", json=sample_product)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_create_product_empty_name(self, client, sample_product):
        sample_product["name"] = ""
        response = client.post("/products/", json=sample_product)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_create_product_whitespace_name(self, client, sample_product):
        sample_product["name"] = "   "
        response = client.post("/products/", json=sample_product)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_create_product_name_too_long(self, client, sample_product):
        sample_product["name"] = "a" * 101
        response = client.post("/products/", json=sample_product)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


class TestReadProducts:
    def test_read_products_empty(self, client):
        response = client.get("/products/")
        assert response.status_code == status.HTTP_200_OK
        assert response.json() == []

    def test_read_products_with_data(self, client, sample_product):
        client.post("/products/", json=sample_product)
        response = client.get("/products/")
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert len(data) == 1
        assert data[0]["name"] == sample_product["name"]

    def test_read_products_pagination(self, client):
        for i in range(5):
            client.post("/products/", json={"name": f"Product {i}", "price": 10.0, "quantity": 5})
        response = client.get("/products/?skip=2&limit=2")
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert len(data) == 2

    def test_read_products_invalid_skip(self, client):
        response = client.get("/products/?skip=-1")
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_read_products_invalid_limit(self, client):
        response = client.get("/products/?limit=0")
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_read_products_limit_too_high(self, client):
        response = client.get("/products/?limit=1001")
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


class TestReadProduct:
    def test_read_product_success(self, client, sample_product):
        create_response = client.post("/products/", json=sample_product)
        product_id = create_response.json()["id"]
        response = client.get(f"/products/{product_id}")
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["id"] == product_id
        assert data["name"] == sample_product["name"]

    def test_read_product_not_found(self, client):
        response = client.get("/products/999")
        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert response.json()["detail"] == "Product not found"

    def test_read_product_invalid_id_zero(self, client):
        response = client.get("/products/0")
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_read_product_invalid_id_negative(self, client):
        response = client.get("/products/-1")
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


class TestUpdateProduct:
    def test_update_product_success(self, client, sample_product):
        create_response = client.post("/products/", json=sample_product)
        product_id = create_response.json()["id"]
        update_data = {"name": "Updated Name", "price": 39.99}
        response = client.put(f"/products/{product_id}", json=update_data)
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["name"] == "Updated Name"
        assert data["price"] == 39.99
        assert data["quantity"] == sample_product["quantity"]

    def test_update_product_partial(self, client, sample_product):
        create_response = client.post("/products/", json=sample_product)
        product_id = create_response.json()["id"]
        response = client.put(f"/products/{product_id}", json={"quantity": 200})
        assert response.status_code == status.HTTP_200_OK
        assert response.json()["quantity"] == 200
        assert response.json()["name"] == sample_product["name"]

    def test_update_product_not_found(self, client):
        response = client.put("/products/999", json={"name": "New Name"})
        assert response.status_code == status.HTTP_404_NOT_FOUND

    def test_update_product_invalid_id(self, client):
        response = client.put("/products/0", json={"name": "New Name"})
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_update_product_invalid_price(self, client, sample_product):
        create_response = client.post("/products/", json=sample_product)
        product_id = create_response.json()["id"]
        response = client.put(f"/products/{product_id}", json={"price": -10})
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_update_product_empty_name(self, client, sample_product):
        create_response = client.post("/products/", json=sample_product)
        product_id = create_response.json()["id"]
        response = client.put(f"/products/{product_id}", json={"name": ""})
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


class TestDeleteProduct:
    def test_delete_product_success(self, client, sample_product):
        create_response = client.post("/products/", json=sample_product)
        product_id = create_response.json()["id"]
        response = client.delete(f"/products/{product_id}")
        assert response.status_code == status.HTTP_204_NO_CONTENT
        get_response = client.get(f"/products/{product_id}")
        assert get_response.status_code == status.HTTP_404_NOT_FOUND

    def test_delete_product_not_found(self, client):
        response = client.delete("/products/999")
        assert response.status_code == status.HTTP_404_NOT_FOUND

    def test_delete_product_invalid_id(self, client):
        response = client.delete("/products/0")
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


class TestHealthCheck:
    def test_health_check(self, client):
        response = client.get("/health")
        assert response.status_code == status.HTTP_200_OK
        assert response.json() == {"status": "healthy"}