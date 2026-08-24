import pytest

def get_auth_headers(client):
    # Register and login a test user
    client.post(
        "/auth/register",
        json={
            "username": "profileuser",
            "email": "profileuser@example.com",
            "password": "password123",
            "firstName": "John",
            "lastName": "Doe",
            "phone": "555-0199"
        }
    )
    login_response = client.post(
        "/auth/login",
        json={
            "username": "profileuser",
            "password": "password123"
        }
    )
    token = login_response.json()["token"]
    return {"Authorization": f"Bearer {token}"}

def test_get_profile_success(client, db):
    headers = get_auth_headers(client)
    
    response = client.get("/users/profile", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "profileuser"
    assert data["email"] == "profileuser@example.com"
    assert data["firstName"] == "John"
    assert data["lastName"] == "Doe"
    assert data["phone"] == "555-0199"
    assert "createdAt" in data
    assert data["profilePictureUrl"] is None

def test_update_profile_success(client, db):
    headers = get_auth_headers(client)
    
    response = client.put(
        "/users/profile",
        json={
            "firstName": "Johnny",
            "lastName": "Smith",
            "phone": "555-1234",
            "profilePictureUrl": "https://example.com/avatar.jpg"
        },
        headers=headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["firstName"] == "Johnny"
    assert data["lastName"] == "Smith"
    assert data["phone"] == "555-1234"
    assert data["profilePictureUrl"] == "https://example.com/avatar.jpg"

    # Verify via subsequent GET
    get_response = client.get("/users/profile", headers=headers)
    assert get_response.status_code == 200
    get_data = get_response.json()
    assert get_data["firstName"] == "Johnny"
    assert get_data["lastName"] == "Smith"
    assert get_data["phone"] == "555-1234"
    assert get_data["profilePictureUrl"] == "https://example.com/avatar.jpg"

def test_delete_profile_success(client, db):
    headers = get_auth_headers(client)
    
    # Delete profile
    response = client.delete("/users/profile", headers=headers)
    assert response.status_code == 200
    assert response.json()["message"] == "Account deactivated successfully!"

    # Subsequent GET profile should return 401 Unauthorized because credentials no longer exist in DB
    get_response = client.get("/users/profile", headers=headers)
    assert get_response.status_code == 401
