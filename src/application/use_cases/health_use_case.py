import time
import asyncio
from datetime import datetime
from typing import List

from src.domain.entities.health import SystemHealth, HealthStatus, HealthCheckResult
from src.domain.interfaces.health_interfaces import IHealthChecker
from src.infrastructure.config.settings import Settings


class HealthUseCase:
    """Caso de uso simplificado para todas as operações de saúde"""
    
    def __init__(self, health_checkers: List[IHealthChecker], settings: Settings):
        self._health_checkers = health_checkers
        self._settings = settings
        self._start_time = time.time()
    
    async def get_health(self) -> SystemHealth:
        """Executa verificação completa de saúde"""
        checks = {}
        overall_status = HealthStatus.HEALTHY
        
        # Executar verificações em paralelo
        tasks = [self._execute_check(checker) for checker in self._health_checkers]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Processar resultados
        for i, result in enumerate(results):
            checker = self._health_checkers[i]
            
            if isinstance(result, Exception):
                check_result = HealthCheckResult(
                    name=checker.name,
                    status=HealthStatus.UNHEALTHY,
                    message=f"Erro: {str(result)}",
                    response_time_ms=0.0
                )
            else:
                check_result = result
            
            checks[checker.name] = check_result
            
            # Determinar status geral
            if check_result.status == HealthStatus.UNHEALTHY:
                overall_status = HealthStatus.UNHEALTHY
            elif check_result.status == HealthStatus.DEGRADED and overall_status == HealthStatus.HEALTHY:
                overall_status = HealthStatus.DEGRADED
        
        return SystemHealth(
            status=overall_status,
            timestamp=datetime.utcnow(),
            version=self._settings.app_version,
            uptime_seconds=time.time() - self._start_time,
            checks=checks
        )
    
    async def check_readiness(self) -> bool:
        """Verifica readiness - lógica simples"""
        health = await self.get_health()
        return health.is_ready()
    
    async def check_liveness(self) -> bool:
        """Verifica liveness - teste básico de responsividade"""
        try:
            start = time.time()
            await asyncio.sleep(0.001)
            return (time.time() - start) < 1.0
        except:
            return False
    
    async def _execute_check(self, checker: IHealthChecker) -> HealthCheckResult:
        """Executa verificação individual"""
        try:
            return await checker.check()
        except Exception as e:
            return HealthCheckResult(
                name=checker.name,
                status=HealthStatus.UNHEALTHY,
                message=f"Erro: {str(e)}",
                response_time_ms=0.0
            )