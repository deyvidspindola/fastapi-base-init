import time
import asyncio
from datetime import datetime
from typing import List

from src.domain.entities.health import SystemHealth, HealthStatus, HealthCheckResult
from src.domain.interfaces.health_interfaces import IHealthChecker, IHealthRepository
from src.infrastructure.config.settings import Settings


class GetHealthUseCase:
    """Caso de uso para obter estado geral de saúde"""
    
    def __init__(
        self, 
        health_checkers: List[IHealthChecker],
        health_repository: IHealthRepository,
        settings: Settings
    ):
        self._health_checkers = health_checkers
        self._health_repository = health_repository
        self._settings = settings
        self._start_time = time.time()
    
    async def execute(self) -> SystemHealth:
        """Executa verificação completa de saúde"""
        checks = {}
        overall_status = HealthStatus.HEALTHY
        
        # Executar todas as verificações em paralelo
        tasks = []
        for checker in self._health_checkers:
            tasks.append(self._execute_single_check(checker))
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Processar resultados
        for i, result in enumerate(results):
            checker = self._health_checkers[i]
            
            if isinstance(result, Exception):
                # Se um checker falhar, marcar como unhealthy
                check_result = HealthCheckResult(
                    name=checker.name,
                    status=HealthStatus.UNHEALTHY,
                    message=f"Erro na verificação: {str(result)}",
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
        
        # Criar resultado final
        system_health = SystemHealth(
            status=overall_status,
            timestamp=datetime.utcnow(),
            version=self._settings.app_version,
            uptime_seconds=time.time() - self._start_time,
            checks=checks
        )
        
        # Salvar no repositório (opcional, para histórico)
        await self._health_repository.save_health_check(system_health)
        
        return system_health
    
    async def _execute_single_check(self, checker: IHealthChecker) -> HealthCheckResult:
        """Executa uma única verificação com tratamento de erros"""
        try:
            return await checker.check()
        except Exception as e:
            return HealthCheckResult(
                name=checker.name,
                status=HealthStatus.UNHEALTHY,
                message=f"Erro na verificação: {str(e)}",
                response_time_ms=0.0
            )