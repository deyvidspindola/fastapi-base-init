import pytest
from unittest.mock import Mock
from src.domain.entities.user import User

class TestUser:
    def test_should_verify_password_correctly(self):
        # Arrange
        user = User(username="testuser", password_hash="password123")
        
        # Act
        result = user.verify_password("password123")
        
        # Assert
        assert result is True
    
    def test_should_not_verify_wrong_password(self):
        # Arrange
        user = User(username="testuser", password_hash="password123")
        
        # Act
        result = user.verify_password("wrongpassword")
        
        # Assert
        assert result is False
    
    def test_should_return_active_status(self):
        # Arrange
        user = User(username="testuser", password_hash="password123", is_active=True)
        
        # Act
        result = user.is_user_active()
        
        # Assert
        assert result is True
    
    def test_should_return_inactive_status(self):
        # Arrange
        user = User(username="testuser", password_hash="password123", is_active=False)
        
        # Act
        result = user.is_user_active()
        
        # Assert
        assert result is False