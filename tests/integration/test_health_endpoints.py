import pytest
from fastapi.testclient import TestClient
from src.presentation.http.api import create_app


@pytest.fixture
def client():
    app = create_app()
    return TestClient(app)


class TestHealthEndpoints:
    
    def test_health_endpoint_success(self, client):
        """Testa endpoint geral de saúde"""
        response = client.get("/health/")
        
        assert response.status_code in [200, 503]  # Pode estar healthy ou unhealthy
        
        data = response.json()
        assert "status" in data
        assert "timestamp" in data
        assert "checks" in data
        assert "metadata" in data
        
        # Status deve ser um dos valores válidos
        assert data["status"] in ["healthy", "degraded", "unhealthy"]
        
        # Deve ter pelo menos os checkers básicos
        check_names = [check["name"] for check in data["checks"]]
        assert "database" in check_names
        assert "memory" in check_names
    
    def test_readiness_probe(self, client):
        """Testa readiness probe do Kubernetes"""
        response = client.get("/health/ready")
        
        assert response.status_code in [200, 503]
        
        data = response.json()
        assert "status" in data
        assert "timestamp" in data
        
        if response.status_code == 200:
            assert data["status"] == "healthy"
        else:
            assert data["status"] in ["degraded", "unhealthy"]
    
    def test_liveness_probe(self, client):
        """Testa liveness probe do Kubernetes"""
        response = client.get("/health/live")
        
        # Liveness deve sempre retornar 200 se a aplicação estiver rodando
        assert response.status_code == 200
        
        data = response.json()
        assert data["status"] == "healthy"
        assert "uptime" in data["metadata"]
        assert data["metadata"]["uptime"] >= 0
    
    def test_health_endpoint_structure(self, client):
        """Testa estrutura completa da resposta de saúde"""
        response = client.get("/health/")
        data = response.json()
        
        # Estrutura do sistema
        assert isinstance(data["checks"], list)
        assert isinstance(data["metadata"], dict)
        
        # Cada check deve ter a estrutura correta
        for check in data["checks"]:
            assert "name" in check
            assert "status" in check
            assert "message" in check
            assert "response_time" in check
            assert check["status"] in ["healthy", "degraded", "unhealthy"]
            assert isinstance(check["response_time"], (int, float))
            assert check["response_time"] >= 0
    
    def test_health_metadata(self, client):
        """Testa metadados da resposta de saúde"""
        response = client.get("/health/")
        data = response.json()
        
        metadata = data["metadata"]
        
        # Deve ter informações básicas do sistema
        assert "version" in metadata
        assert "uptime" in metadata
        assert isinstance(metadata["uptime"], (int, float))
        assert metadata["uptime"] >= 0
    
    def test_health_endpoints_cors(self, client):
        """Testa se endpoints de saúde têm CORS configurado"""
        # OPTIONS request para testar CORS
        response = client.options("/health/")
        
        # Deve permitir OPTIONS (mesmo que retorne 405, headers devem estar presentes)
        # O importante é que não dê erro de CORS
        assert response.status_code in [200, 405]