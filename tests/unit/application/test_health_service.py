import pytest
from unittest.mock import Mock, AsyncMock
from src.application.use_cases.health_use_case import HealthUseCase
from src.domain.entities.health import HealthCheckResult, HealthStatus, SystemHealth
from src.domain.interfaces.health_interfaces import IHealthChecker
from src.infrastructure.config.settings import Settings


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
def health_use_case(mock_healthy_checker):
    settings = Mock(spec=Settings)
    settings.app_version = "1.0.0"
    return HealthUseCase([mock_healthy_checker], settings)


class TestHealthUseCase:
    
    @pytest.mark.asyncio
    async def test_get_health_all_healthy(self, health_use_case, mock_healthy_checker):
        """Testa verificação com todos os checkers saudáveis"""
        result = await health_use_case.get_health()
        
        assert isinstance(result, SystemHealth)
        assert result.status == HealthStatus.HEALTHY
        assert len(result.checks) == 1
        assert "mock_healthy" in result.checks
        mock_healthy_checker.check.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_get_health_with_unhealthy_checker(self, mock_unhealthy_checker):
        """Testa verificação com checker não saudável"""
        settings = Mock(spec=Settings)
        settings.app_version = "1.0.0"
        use_case = HealthUseCase([mock_unhealthy_checker], settings)
        result = await use_case.get_health()
        
        assert result.status == HealthStatus.UNHEALTHY
        assert len(result.checks) == 1
        assert result.checks["mock_unhealthy"].status == HealthStatus.UNHEALTHY
    
    @pytest.mark.asyncio
    async def test_get_health_mixed_results(self, mock_healthy_checker, mock_unhealthy_checker):
        """Testa verificação com checkers mistos"""
        settings = Mock(spec=Settings)
        settings.app_version = "1.0.0"
        use_case = HealthUseCase([mock_healthy_checker, mock_unhealthy_checker], settings)
        result = await use_case.get_health()
        
        # Sistema deve estar unhealthy quando há problemas críticos
        assert result.status == HealthStatus.UNHEALTHY
        assert len(result.checks) == 2
    
    @pytest.mark.asyncio
    async def test_check_readiness(self, health_use_case):
        """Testa readiness com todos os checkers saudáveis"""
        result = await health_use_case.check_readiness()
        
        assert isinstance(result, bool)
        assert result is True
    
    @pytest.mark.asyncio
    async def test_check_liveness(self, health_use_case):
        """Testa liveness - deve sempre ser saudável se a aplicação estiver rodando"""
        result = await health_use_case.check_liveness()
        
        assert isinstance(result, bool)
        assert result is True
    
    def test_health_use_case_initialization(self, health_use_case, mock_healthy_checker):
        """Testa inicialização do use case"""
        assert len(health_use_case._health_checkers) == 1
        assert health_use_case._health_checkers[0] == mock_healthy_checker
        assert health_use_case._settings is not None
    
    @pytest.mark.asyncio
    async def test_get_health_with_exception(self):
        """Testa verificação quando checker lança exceção"""
        failing_checker = Mock(spec=IHealthChecker)
        failing_checker.name = "failing"
        failing_checker.check = AsyncMock(side_effect=Exception("Connection error"))
        
        settings = Mock(spec=Settings)
        settings.app_version = "1.0.0"
        use_case = HealthUseCase([failing_checker], settings)
        result = await use_case.get_health()
        
        assert result.status == HealthStatus.UNHEALTHY
        assert len(result.checks) == 1
        assert result.checks["failing"].status == HealthStatus.UNHEALTHY
        assert "Connection error" in result.checks["failing"].message