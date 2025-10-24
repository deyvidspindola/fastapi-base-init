# Fixtures globais para testes
import pytest
from unittest.mock import Mock
from fastapi.testclient import TestClient
from src.presentation.http.api import create_app
from src.domain.entities.user import User
from src.infrastructure.config.settings import Settings
from src.infrastructure.repositories.user_repository_impl import InMemoryUserRepository
from src.infrastructure.external_services.jwt_token_service import JWTTokenService
from src.application.use_cases.login_use_case import LoginUseCase
from src.presentation.http.controllers.auth_controller import AuthController

@pytest.fixture
def client():
    """Cliente de teste para a API"""
    return TestClient(create_app())

@pytest.fixture  
def mock_user():
    """Usuário mock para testes"""
    return User(username="testuser", password_hash="password123", is_active=True)

@pytest.fixture
def mock_user_repository():
    """Mock do repositório de usuário"""
    return Mock()

@pytest.fixture
def mock_token_service():
    """Mock do serviço de token"""
    return Mock()

@pytest.fixture
def test_settings():
    """Settings para testes"""
    settings = Settings()
    settings.secret_key = "test_secret_key"
    settings.algorithm = "HS256"
    settings.access_token_expire_minutes = 30
    return settings

@pytest.fixture
def test_auth_controller(test_settings):
    """Controller configurado para testes"""
    user_repository = InMemoryUserRepository()
    token_service = JWTTokenService(test_settings)
    login_use_case = LoginUseCase(user_repository, token_service)
    return AuthController(login_use_case)

@pytest.fixture
def test_client(test_auth_controller):
    """Cliente de teste com DI configurada"""
    # Configurar dependency injection para testes
    import src.presentation.http.routes.auth_routes as auth_routes_module
    auth_routes_module.get_auth_controller = lambda: test_auth_controller
    
    return TestClient(create_app())

# Marcar testes por categoria
def pytest_configure(config):
    config.addinivalue_line("markers", "unit: Unit tests")
    config.addinivalue_line("markers", "integration: Integration tests") 
    config.addinivalue_line("markers", "e2e: End-to-end tests")