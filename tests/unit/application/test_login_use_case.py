import pytest
from unittest.mock import Mock
from src.application.use_cases.login_use_case import LoginUseCase
from src.application.dtos.login_dto import LoginInputDTO, LoginOutputDTO
from src.domain.entities.user import User

class TestLoginUseCase:
    def setup_method(self):
        # Arrange - Mocks
        self.user_repository_mock = Mock()
        self.token_service_mock = Mock()
        self.login_use_case = LoginUseCase(self.user_repository_mock, self.token_service_mock)
    
    def test_should_login_successfully_with_valid_credentials(self):
        # Arrange
        user = User(username="testuser", password_hash="password123", is_active=True)
        self.user_repository_mock.find_by_username.return_value = user
        self.token_service_mock.generate_token.return_value = "fake_token"
        
        input_dto = LoginInputDTO(username="testuser", password="password123")
        
        # Act
        result = self.login_use_case.execute(input_dto)
        
        # Assert
        assert result is not None
        assert isinstance(result, LoginOutputDTO)
        assert result.access_token == "fake_token"
        assert result.token_type == "bearer"
        
        self.user_repository_mock.find_by_username.assert_called_once_with("testuser")
        self.token_service_mock.generate_token.assert_called_once_with({"sub": "testuser"})
    
    def test_should_return_none_when_user_not_found(self):
        # Arrange
        self.user_repository_mock.find_by_username.return_value = None
        input_dto = LoginInputDTO(username="nonexistent", password="password123")
        
        # Act
        result = self.login_use_case.execute(input_dto)
        
        # Assert
        assert result is None
        self.user_repository_mock.find_by_username.assert_called_once_with("nonexistent")
        self.token_service_mock.generate_token.assert_not_called()
    
    def test_should_return_none_when_password_is_wrong(self):
        # Arrange
        user = User(username="testuser", password_hash="password123", is_active=True)
        self.user_repository_mock.find_by_username.return_value = user
        
        input_dto = LoginInputDTO(username="testuser", password="wrongpassword")
        
        # Act
        result = self.login_use_case.execute(input_dto)
        
        # Assert
        assert result is None
        self.token_service_mock.generate_token.assert_not_called()
    
    def test_should_return_none_when_user_is_inactive(self):
        # Arrange
        user = User(username="testuser", password_hash="password123", is_active=False)
        self.user_repository_mock.find_by_username.return_value = user
        
        input_dto = LoginInputDTO(username="testuser", password="password123")
        
        # Act
        result = self.login_use_case.execute(input_dto)
        
        # Assert
        assert result is None
        self.token_service_mock.generate_token.assert_not_called()