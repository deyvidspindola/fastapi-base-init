import pytest
from unittest.mock import Mock
from src.infrastructure.repositories.user_repository_impl import InMemoryUserRepository
from src.domain.entities.user import User

class TestInMemoryUserRepository:
    def setup_method(self):
        self.repository = InMemoryUserRepository()
    
    def test_should_find_existing_user_by_username(self):
        # Act
        user = self.repository.find_by_username("admin")
        
        # Assert
        assert user is not None
        assert user.username == "admin"
        assert user.password_hash == "admin"
        assert user.is_active is True
    
    def test_should_return_none_for_nonexistent_user(self):
        # Act
        user = self.repository.find_by_username("nonexistent")
        
        # Assert
        assert user is None
    
    def test_should_save_new_user(self):
        # Arrange
        new_user = User(username="newuser", password_hash="newpassword", is_active=True)
        
        # Act
        saved_user = self.repository.save(new_user)
        
        # Assert
        assert saved_user == new_user
        
        # Verify user was actually saved
        found_user = self.repository.find_by_username("newuser")
        assert found_user is not None
        assert found_user.username == "newuser"