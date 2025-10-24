import pytest
from fastapi.testclient import TestClient
from unittest.mock import Mock, patch
from tests.fixtures.auth_fixtures import test_client

class TestAuthRoutes:
    def test_should_login_successfully_with_valid_credentials(self, test_client):
        # Arrange
        login_data = {
            "username": "admin",
            "password": "admin"
        }
        
        # Act
        response = test_client.post("/auth/login", json=login_data)
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
    
    def test_should_return_401_with_invalid_credentials(self, test_client):
        # Arrange
        login_data = {
            "username": "admin",
            "password": "wrongpassword"
        }
        
        # Act
        response = test_client.post("/auth/login", json=login_data)
        
        # Assert
        assert response.status_code == 401
        data = response.json()
        assert "detail" in data
    
    def test_should_return_422_with_missing_username(self, test_client):
        # Arrange
        login_data = {
            "password": "admin"
        }
        
        # Act
        response = test_client.post("/auth/login", json=login_data)
        
        # Assert
        assert response.status_code == 422
    
    def test_should_return_422_with_empty_password(self, test_client):
        # Arrange
        login_data = {
            "username": "admin",
            "password": ""
        }
        
        # Act
        response = test_client.post("/auth/login", json=login_data)
        
        # Assert
        assert response.status_code == 422