import pytest
from decimal import Decimal
from models.product import Category, Product

def seed_catalog(db):
    category = Category(name="Electronics", description="Gadgets and devices")
    db.add(category)
    db.commit()
    db.refresh(category)
    
    product = Product(
        name="Smartphone",
        description="Flagship smartphone",
        price=Decimal("799.99"),
        stock=10,
        category_id=category.id
    )
    db.add(product)
    db.commit()
    db.refresh(product)
    return category, product

def get_auth_headers(client):
    # Register and login a test user
    client.post(
        "/auth/register",
        json={
            "username": "customer",
            "email": "customer@example.com",
            "password": "password123"
        }
    )
    login_response = client.post(
        "/auth/login",
        json={
            "username": "customer",
            "password": "password123"
        }
    )
    token = login_response.json()["token"]
    return {"Authorization": f"Bearer {token}"}

def test_add_to_cart(client, db):
    _, product = seed_catalog(db)
    headers = get_auth_headers(client)
    
    response = client.post(
        "/cart/add",
        json={
            "productId": product.id,
            "quantity": 2
        },
        headers=headers
    )
    assert response.status_code == 200
    data = response.json()
    assert len(data["items"]) == 1
    assert data["items"][0]["productId"] == product.id
    assert data["items"][0]["quantity"] == 2
    assert Decimal(str(data["totalPrice"])) == Decimal("1599.98")

def test_place_order_success(client, db):
    _, product = seed_catalog(db)
    headers = get_auth_headers(client)
    
    # 1. Add to cart
    client.post(
        "/cart/add",
        json={"productId": product.id, "quantity": 3},
        headers=headers
    )
    
    # 2. Place order
    response = client.post(
        "/orders",
        json={
            "shippingAddress": "123 Test St, Silicon Valley",
            "paymentMethod": "Razorpay"
        },
        headers=headers
    )
    assert response.status_code == 200
    order = response.json()
    assert order["orderStatus"] == "PLACED"
    assert order["paymentStatus"] == "COMPLETED"
    assert Decimal(str(order["totalPrice"])) == Decimal("2399.97")
    
    # Check that product stock was decremented (from 10 to 7)
    db.refresh(product)
    assert product.stock == 7

def test_checkout_insufficient_stock(client, db):
    _, product = seed_catalog(db)
    headers = get_auth_headers(client)
    
    # Add to cart quantity larger than stock (stock is 10, add 11)
    client.post(
        "/cart/add",
        json={"productId": product.id, "quantity": 11},
        headers=headers
    )
    
    # Place order - should fail
    response = client.post(
        "/orders",
        json={
            "shippingAddress": "123 Test St",
            "paymentMethod": "COD"
        },
        headers=headers
    )
    assert response.status_code == 400
    assert "Insufficient stock" in response.json()["detail"]
    
    # Check product stock remains 10
    db.refresh(product)
    assert product.stock == 10

def test_cancel_order_restores_stock(client, db):
    _, product = seed_catalog(db)
    headers = get_auth_headers(client)
    
    # 1. Add and checkout
    client.post(
        "/cart/add",
        json={"productId": product.id, "quantity": 4},
        headers=headers
    )
    order_response = client.post(
        "/orders",
        json={"shippingAddress": "123 Test St", "paymentMethod": "COD"},
        headers=headers
    )
    order_id = order_response.json()["id"]
    
    # Stock should be 6
    db.refresh(product)
    assert product.stock == 6
    
    # 2. Cancel order
    cancel_response = client.put(
        f"/orders/{order_id}/cancel",
        headers=headers
    )
    assert cancel_response.status_code == 200
    assert cancel_response.json()["orderStatus"] == "CANCELLED"
    
    # Stock should be restored to 10
    db.refresh(product)
    assert product.stock == 10
