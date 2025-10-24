import pytest
from src.infrastructure.health.health_checkers import DatabaseHealthChecker, MemoryHealthChecker
from src.application.health.models import HealthStatus


class TestDatabaseHealthChecker:
    
    def test_name_property(self):
        """Testa se o nome do checker está correto"""
        checker = DatabaseHealthChecker()
        assert checker.name == "database"
    
    @pytest.mark.asyncio
    async def test_check_healthy(self):
        """Testa verificação de saúde do banco (simulado)"""
        checker = DatabaseHealthChecker()
        result = await checker.check()
        
        assert result.name == "database"
        assert result.status == HealthStatus.HEALTHY
        assert "operacional" in result.message.lower() or "successful" in result.message.lower()
        assert result.response_time_ms > 0
        assert result.details is None or "error" not in result.details


class TestMemoryHealthChecker:
    
    def test_name_property(self):
        """Testa se o nome do checker está correto"""
        checker = MemoryHealthChecker()
        assert checker.name == "memory"
    
    @pytest.mark.asyncio
    async def test_check_memory_usage(self):
        """Testa verificação de uso de memória"""
        checker = MemoryHealthChecker()
        result = await checker.check()
        
        assert result.name == "memory"
        assert result.status in [HealthStatus.HEALTHY, HealthStatus.DEGRADED, HealthStatus.UNHEALTHY]
        assert result.response_time_ms >= 0  # Pode ser 0 se psutil não estiver instalado
        assert len(result.message) > 0
        
        # Se psutil estiver disponível, deve ter details com informações de memória
        if result.details is not None:
            assert "used_percent" in result.details
            assert "available_bytes" in result.details
            assert "total_bytes" in result.details
            
            # Valores devem ser números positivos
            assert result.details["used_percent"] >= 0
            assert result.details["available_bytes"] >= 0
            assert result.details["total_bytes"] > 0
    
    @pytest.mark.asyncio
    async def test_memory_status_thresholds(self):
        """Testa se os thresholds de memória estão funcionando"""
        checker = MemoryHealthChecker()
        result = await checker.check()
        
        # Só testa thresholds se psutil estiver disponível
        if result.details is not None and "used_percent" in result.details:
            memory_percent = result.details["used_percent"]
            
            if memory_percent >= 90:
                assert result.status == HealthStatus.UNHEALTHY
            elif memory_percent >= 75:
                assert result.status == HealthStatus.DEGRADED
            else:
                assert result.status == HealthStatus.HEALTHY
        else:
            # Se não tem psutil, deve retornar healthy como fallback
            assert result.status == HealthStatus.HEALTHY