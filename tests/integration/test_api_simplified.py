"""
Teste de integração simples para verificar se a API está funcionando
"""
import pytest
from fastapi.testclient import TestClient
from debug_app import create_simple_app

@pytest.fixture
def client():
    return TestClient(create_simple_app())

def test_health_endpoint_works(client):
    """Testa se o endpoint de health funciona"""
    response = client.get("/health/")
    
    assert response.status_code in [200, 503]  # Pode estar healthy ou não
    data = response.json()
    
    # Estrutura básica
    assert "status" in data
    assert "timestamp" in data
    assert "version" in data
    assert "uptime_seconds" in data
    assert "checks" in data
    
    # Deve ter os checkers básicos
    assert "database" in data["checks"]
    assert "memory" in data["checks"]

def test_readiness_endpoint_works(client):
    """Testa se o endpoint de readiness funciona"""
    response = client.get("/health/ready")
    
    assert response.status_code in [200, 503]
    data = response.json()
    
    assert "ready" in data
    assert "message" in data

def test_liveness_endpoint_works(client):
    """Testa se o endpoint de liveness funciona"""
    response = client.get("/health/live")
    
    # Liveness deve sempre funcionar se a app estiver rodando
    assert response.status_code == 200
    data = response.json()
    
    assert data["alive"] is True
    assert "message" in data

def test_auth_login_works(client):
    """Testa se o login funciona"""
    response = client.post("/auth/login", json={
        "username": "admin",
        "password": "admin"
    })
    
    assert response.status_code == 200
    data = response.json()
    
    assert "access_token" in data
    assert "token_type" in data