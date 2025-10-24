import pytest
from unittest.mock import AsyncMock, Mock
from datetime import datetime
from fastapi import Response
from src.presentation.http.controllers.health_controller import HealthController
from src.application.health.health_service import HealthService
from src.application.health.models import SystemHealth, HealthStatus, HealthCheckResult


@pytest.fixture
def mock_health_service():
    service = Mock(spec=HealthService)
    return service


@pytest.fixture
def health_controller(mock_health_service):
    return HealthController(mock_health_service)


@pytest.fixture
def mock_response():
    return Mock(spec=Response)


class TestHealthController:
    
    @pytest.mark.asyncio
    async def test_get_health_healthy_system(self, health_controller, mock_health_service, mock_response):
        """Testa endpoint de saúde com sistema saudável"""
        healthy_result = SystemHealth(
            status=HealthStatus.HEALTHY,
            timestamp=datetime.now(),
            version="1.0.0",
            uptime_seconds=3600.0,
            checks={
                "database": HealthCheckResult(
                    name="database",
                    status=HealthStatus.HEALTHY,
                    message="OK",
                    response_time_ms=10.0
                )
            }
        )
        
        mock_health_service.get_health = AsyncMock(return_value=healthy_result)
        
        result = await health_controller.get_health(mock_response)
        
        # O controller retorna um dict, não o objeto SystemHealth
        assert isinstance(result, dict)
        assert result["status"] == "healthy"
        assert "checks" in result
        assert mock_response.status_code == 200
        mock_health_service.get_health.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_get_health_degraded_system(self, health_controller, mock_health_service, mock_response):
        """Testa endpoint de saúde com sistema degradado"""
        degraded_result = SystemHealth(
            status=HealthStatus.DEGRADED,
            timestamp=datetime.now(),
            version="1.0.0",
            uptime_seconds=3600.0,
            checks={
                "database": HealthCheckResult(
                    name="database",
                    status=HealthStatus.HEALTHY,
                    message="OK",
                    response_time_ms=10.0
                ),
                "cache": HealthCheckResult(
                    name="cache",
                    status=HealthStatus.UNHEALTHY,
                    message="Connection timeout",
                    response_time_ms=5000.0,
                    details={"error": "Timeout after 5 seconds"}
                )
            }
        )
        
        mock_health_service.get_health = AsyncMock(return_value=degraded_result)
        
        result = await health_controller.get_health(mock_response)
        
        assert isinstance(result, dict)
        assert result["status"] == "degraded"
        assert "checks" in result
        assert mock_response.status_code == 200  # Degraded ainda retorna 200
    
    @pytest.mark.asyncio
    async def test_get_health_unhealthy_system(self, health_controller, mock_health_service, mock_response):
        """Testa endpoint de saúde com sistema não saudável"""
        unhealthy_result = SystemHealth(
            status=HealthStatus.UNHEALTHY,
            timestamp=datetime.now(),
            version="1.0.0",
            uptime_seconds=3600.0,
            checks={
                "database": HealthCheckResult(
                    name="database",
                    status=HealthStatus.UNHEALTHY,
                    message="Connection failed",
                    response_time_ms=0.0,
                    details={"error": "Cannot connect to database"}
                )
            }
        )
        
        mock_health_service.get_health = AsyncMock(return_value=unhealthy_result)
        
        result = await health_controller.get_health(mock_response)
        
        assert isinstance(result, dict)
        assert result["status"] == "unhealthy"
        assert "checks" in result
        assert mock_response.status_code == 503
    
    @pytest.mark.asyncio
    async def test_get_readiness_ready(self, health_controller, mock_health_service, mock_response):
        """Testa readiness probe quando sistema está pronto"""
        ready_result = SystemHealth(
            status=HealthStatus.HEALTHY,
            timestamp=datetime.now(),
            version="1.0.0",
            uptime_seconds=3600.0,
            checks={}
        )
        
        mock_health_service.is_ready = AsyncMock(return_value=True)
        
        result = await health_controller.get_readiness(mock_response)
        
        assert result["ready"] is True
        assert "message" in result
        assert mock_response.status_code == 200
    
    @pytest.mark.asyncio
    async def test_get_readiness_not_ready(self, health_controller, mock_health_service, mock_response):
        """Testa readiness probe quando sistema não está pronto"""
        not_ready_result = SystemHealth(
            status=HealthStatus.UNHEALTHY,
            timestamp=datetime.now(),
            version="1.0.0",
            uptime_seconds=3600.0,
            checks={}
        )
        
        mock_health_service.get_readiness = AsyncMock(return_value=not_ready_result)
        
        # Mockear para retornar False para is_ready
        mock_health_service.is_ready = AsyncMock(return_value=False)
        
        result = await health_controller.get_readiness(mock_response)
        
        assert result["ready"] is False
        assert "message" in result
        assert mock_response.status_code == 503
    
    @pytest.mark.asyncio
    async def test_get_liveness(self, health_controller, mock_health_service, mock_response):
        """Testa liveness probe"""
        liveness_result = SystemHealth(
            status=HealthStatus.HEALTHY,
            timestamp=datetime.now(),
            version="1.0.0",
            uptime_seconds=3600.0,
            checks={}
        )
        
        mock_health_service.is_alive = AsyncMock(return_value=True)
        
        result = await health_controller.get_liveness(mock_response)
        
        assert result["alive"] is True
        assert "message" in result
        assert mock_response.status_code == 200