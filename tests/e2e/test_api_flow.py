import pytest
from fastapi.testclient import TestClient
from src.presentation.http.api import create_app

class TestAPIEndToEnd:
    def setup_method(self):
        self.client = TestClient(create_app())
    
    def test_complete_authentication_flow(self):
        # 1. Tentativa de login com credenciais inválidas
        response = self.client.post("/auth/login", json={
            "username": "invalid",
            "password": "invalid"
        })
        assert response.status_code == 401
        
        # 2. Login com credenciais válidas
        response = self.client.post("/auth/login", json={
            "username": "admin",
            "password": "admin"
        })
        assert response.status_code == 200
        token_data = response.json()
        assert "access_token" in token_data
        
        # 3. Usar token para acessar endpoint protegido (quando implementado)
        # headers = {"Authorization": f"Bearer {token_data['access_token']}"}
        # response = self.client.get("/protected-endpoint", headers=headers)
        # assert response.status_code == 200
    
    def test_api_health_check(self):
        # Verifica se a API está funcionando
        response = self.client.get("/docs")
        assert response.status_code == 200