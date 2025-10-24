import pytest
from unittest.mock import Mock, AsyncMock
from src.application.health.health_service import HealthService
from src.application.health.models import HealthCheckResult, HealthStatus, SystemHealth
from src.application.health.interfaces import IHealthChecker


@pytest.fixture
def mock_healthy_checker():
    checker = Mock(spec=IHealthChecker)
    checker.name = "mock_healthy"
    checker.check = AsyncMock(return_value=HealthCheckResult(
        name="mock_healthy",
        status=HealthStatus.HEALTHY,
        message="OK",
        response_time_ms=10.0
    ))
    return checker


@pytest.fixture
def mock_unhealthy_checker():
    checker = Mock(spec=IHealthChecker)
    checker.name = "mock_unhealthy"
    checker.check = AsyncMock(return_value=HealthCheckResult(
        name="mock_unhealthy",
        status=HealthStatus.UNHEALTHY,
        message="Connection failed",
        response_time_ms=50.0,
        details={"error": "Connection timeout"}
    ))
    return checker


@pytest.fixture
def health_service(mock_healthy_checker):
    return HealthService([mock_healthy_checker])


class TestHealthService:
    
    @pytest.mark.asyncio
    async def test_get_health_all_healthy(self, health_service, mock_healthy_checker):
        """Testa verificação com todos os checkers saudáveis"""
        result = await health_service.get_health()
        
        assert isinstance(result, SystemHealth)
        assert result.status == HealthStatus.HEALTHY
        assert len(result.checks) == 1
        assert "mock_healthy" in result.checks
        mock_healthy_checker.check.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_get_health_with_unhealthy_checker(self, mock_unhealthy_checker):
        """Testa verificação com checker não saudável"""
        service = HealthService([mock_unhealthy_checker])
        result = await service.get_health()
        
        assert result.status == HealthStatus.UNHEALTHY
        assert len(result.checks) == 1
        assert result.checks["mock_unhealthy"].status == HealthStatus.UNHEALTHY
    
    @pytest.mark.asyncio
    async def test_get_health_mixed_results(self, mock_healthy_checker, mock_unhealthy_checker):
        """Testa verificação com checkers mistos"""
        service = HealthService([mock_healthy_checker, mock_unhealthy_checker])
        result = await service.get_health()
        
        # Sistema deve estar unhealthy quando há problemas críticos
        assert result.status == HealthStatus.UNHEALTHY
        assert len(result.checks) == 2
    
    @pytest.mark.asyncio
    async def test_get_readiness_all_healthy(self, health_service):
        """Testa readiness com todos os checkers saudáveis"""
        result = await health_service.get_readiness()
        
        assert result.status == HealthStatus.HEALTHY
    
    @pytest.mark.asyncio
    async def test_get_liveness(self, health_service):
        """Testa liveness - deve sempre ser saudável se a aplicação estiver rodando"""
        result = await health_service.get_liveness()
        
        assert result.status == HealthStatus.HEALTHY
        assert result.uptime_seconds >= 0
    
    def test_register_checker(self, health_service, mock_unhealthy_checker):
        """Testa registro de novo checker"""
        initial_count = len(health_service._health_checkers)
        health_service.register_checker(mock_unhealthy_checker)
        
        assert len(health_service._health_checkers) == initial_count + 1
    
    @pytest.mark.asyncio
    async def test_get_health_with_exception(self):
        """Testa verificação quando checker lança exceção"""
        failing_checker = Mock(spec=IHealthChecker)
        failing_checker.name = "failing"
        failing_checker.check = AsyncMock(side_effect=Exception("Connection error"))
        
        service = HealthService([failing_checker])
        result = await service.get_health()
        
        assert result.status == HealthStatus.UNHEALTHY
        assert len(result.checks) == 1
        assert result.checks["failing"].status == HealthStatus.UNHEALTHY
        assert "Connection error" in result.checks["failing"].message