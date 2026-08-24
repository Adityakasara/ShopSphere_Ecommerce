import pytest

def test_registration_success(client):
    response = client.post(
        "/auth/register",
        json={
            "username": "testuser",
            "email": "testuser@example.com",
            "password": "password123",
            "firstName": "Test",
            "lastName": "User",
            "phone": "1234567890",
            "roles": ["customer"]
        }
    )
    assert response.status_code == 200
    assert response.json()["message"] == "User registered successfully!"

def test_login_success(client):
    # Register user first
    client.post(
        "/auth/register",
        json={
            "username": "loginuser",
            "email": "loginuser@example.com",
            "password": "password123",
            "firstName": "Login",
            "lastName": "User",
            "roles": ["customer"]
        }
    )
    
    # Perform login
    response = client.post(
        "/auth/login",
        json={
            "username": "loginuser",
            "password": "password123"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "token" in data
    assert "refreshToken" in data
    assert data["username"] == "loginuser"
    assert data["email"] == "loginuser@example.com"
    assert "ROLE_CUSTOMER" in data["roles"]

def test_login_failure_invalid_credentials(client):
    response = client.post(
        "/auth/login",
        json={
            "username": "nonexistent",
            "password": "wrongpassword"
        }
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "Bad credentials"

def test_token_refresh(client):
    # Register and login to get refresh token
    client.post(
        "/auth/register",
        json={
            "username": "refreshuser",
            "email": "refreshuser@example.com",
            "password": "password123"
        }
    )
    login_response = client.post(
        "/auth/login",
        json={
            "username": "refreshuser",
            "password": "password123"
        }
    )
    refresh_token = login_response.json()["refreshToken"]
    
    # Perform token refresh
    response = client.post(
        "/auth/refresh",
        json={
            "refreshToken": refresh_token
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "accessToken" in data
    assert "refreshToken" in data
