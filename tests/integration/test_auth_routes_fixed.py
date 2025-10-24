import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from src.infrastructure.config.settings import Settings
from src.infrastructure.repositories.user_repository_impl import InMemoryUserRepository
from src.infrastructure.external_services.jwt_token_service import JWTTokenService
from src.application.use_cases.login_use_case import LoginUseCase
from src.presentation.http.controllers.auth_controller import AuthController
from src.presentation.http.routes.auth_routes import router as auth_router

def create_test_app():
    """Cria uma aplicação FastAPI específica para testes"""
    app = FastAPI(title="Test API")
    
    # Configurar dependências para teste
    settings = Settings()
    settings.secret_key = "test_secret"
    settings.algorithm = "HS256"
    settings.access_token_expire_minutes = 30
    
    user_repository = InMemoryUserRepository()
    token_service = JWTTokenService(settings)
    login_use_case = LoginUseCase(user_repository, token_service)
    auth_controller = AuthController(login_use_case)
    
    # Override da função de dependência
    def get_test_auth_controller():
        return auth_controller
    
    # Configurar o router com a dependência de teste
    from fastapi import Depends
    from src.presentation.http.validators.login_validator import LoginRequest
    
    @app.post("/auth/login")
    def login(request: LoginRequest, controller: AuthController = Depends(get_test_auth_controller)):
        return controller.login(request)
    
    return app

class TestAuthRoutes:
    def setup_method(self):
        self.client = TestClient(create_test_app())
    
    def test_should_login_successfully_with_valid_credentials(self):
        # Arrange
        login_data = {
            "username": "admin",
            "password": "admin"
        }
        
        # Act
        response = self.client.post("/auth/login", json=login_data)
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
    
    def test_should_return_401_with_invalid_credentials(self):
        # Arrange
        login_data = {
            "username": "admin",
            "password": "wrongpassword"
        }
        
        # Act
        response = self.client.post("/auth/login", json=login_data)
        
        # Assert
        assert response.status_code == 401
        data = response.json()
        assert "detail" in data
    
    def test_should_return_422_with_missing_username(self):
        # Arrange
        login_data = {
            "password": "admin"
        }
        
        # Act
        response = self.client.post("/auth/login", json=login_data)
        
        # Assert
        assert response.status_code == 422
    
    def test_should_return_422_with_empty_password(self):
        # Arrange
        login_data = {
            "username": "admin",
            "password": ""
        }
        
        # Act
        response = self.client.post("/auth/login", json=login_data)
        
        # Assert
        assert response.status_code == 422