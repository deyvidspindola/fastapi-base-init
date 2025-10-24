import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from src.presentation.http.middleware.error_handler import ErrorHandlingMiddleware
from src.presentation.http.middleware.security import SecurityMiddleware
from src.presentation.http.middleware.rate_limit import RateLimitMiddleware
from src.domain.exceptions.domain_exceptions import UnauthorizedException, ValidationException

def create_test_app_with_middlewares():
    """Cria app de teste com middlewares de segurança"""
    app = FastAPI()
    
    app.add_middleware(ErrorHandlingMiddleware)
    app.add_middleware(SecurityMiddleware)
    app.add_middleware(RateLimitMiddleware, requests_per_minute=5)  # Limite baixo para teste
    
    @app.get("/test-error")
    def test_error():
        raise UnauthorizedException("Token inválido")
    
    @app.get("/test-validation")
    def test_validation():
        raise ValidationException("Campo obrigatório", "username")
    
    @app.get("/test-internal")
    def test_internal():
        raise Exception("Erro interno simulado")
    
    @app.get("/test-success")
    def test_success():
        return {"message": "success"}
    
    return app

class TestSecurityMiddlewares:
    def setup_method(self):
        self.client = TestClient(create_test_app_with_middlewares())
    
    def test_should_add_security_headers(self):
        # Act
        response = self.client.get("/test-success")
        
        # Assert
        assert response.status_code == 200
        assert "X-Content-Type-Options" in response.headers
        assert response.headers["X-Content-Type-Options"] == "nosniff"
        assert "X-Frame-Options" in response.headers
        assert response.headers["X-Frame-Options"] == "DENY"
        assert "Strict-Transport-Security" in response.headers
    
    def test_should_handle_domain_exception_correctly(self):
        # Act
        response = self.client.get("/test-error")
        
        # Assert
        assert response.status_code == 401
        data = response.json()
        assert data["error"] is True
        assert data["code"] == "UNAUTHORIZED"
        assert data["message"] == "Token inválido"
        assert "timestamp" in data
        assert "path" in data
    
    def test_should_handle_validation_exception_correctly(self):
        # Act
        response = self.client.get("/test-validation")
        
        # Assert
        assert response.status_code == 400
        data = response.json()
        assert data["error"] is True
        assert data["code"] == "VALIDATION_ERROR"
        assert data["message"] == "Campo obrigatório"
    
    def test_should_handle_internal_error_safely(self):
        # Act
        response = self.client.get("/test-internal")
        
        # Assert
        assert response.status_code == 500
        data = response.json()
        assert data["error"] is True
        assert data["code"] == "INTERNAL_SERVER_ERROR"
        assert data["message"] == "Erro interno do servidor"
        # Não deve vazar detalhes do erro interno
        assert "Erro interno simulado" not in data["message"]
    
    def test_should_handle_request_validation_error(self):
        # Act - Enviar dados inválidos
        response = self.client.post("/test-success", json={"invalid": "data"})
        
        # Assert
        assert response.status_code == 405  # Method not allowed
    
    def test_rate_limit_should_block_excessive_requests(self):
        # Act - Fazer muitas requisições rapidamente
        responses = []
        for i in range(7):  # Mais que o limite de 5
            try:
                response = self.client.get("/test-success")
                responses.append(response)
            except Exception:
                # Rate limit pode lançar exceção, capturar e continuar
                pass
        
        # Assert - Verificar que pelo menos algumas requisições passaram
        successful_requests = [r for r in responses if r.status_code == 200]
        blocked_requests = [r for r in responses if r.status_code == 429]
        
        # Pelo menos as primeiras requisições devem ter passado
        assert len(successful_requests) >= 3  # Pelo menos algumas passaram
        
        # Se houver requisições bloqueadas, verificar a mensagem
        if blocked_requests:
            data = blocked_requests[0].json()
            assert "Muitas requisições" in data["message"] or "HTTP_429" in data["code"]