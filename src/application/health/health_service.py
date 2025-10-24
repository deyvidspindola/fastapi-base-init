import time
import asyncio
from typing import List, Dict
from datetime import datetime
from src.application.health.interfaces import IHealthChecker
from src.application.health.models import HealthCheckResult, SystemHealth, HealthStatus
from src.infrastructure.config.settings import get_settings

class HealthService:
    """Serviço para gerenciar verificações de saúde"""
    
    def __init__(self, health_checkers: List[IHealthChecker] = None):
        self._health_checkers = health_checkers or []
        self._start_time = time.time()
        self._settings = get_settings()
    
    def register_checker(self, checker: IHealthChecker):
        """Registra um novo verificador de saúde"""
        self._health_checkers.append(checker)
    
    async def get_health(self) -> SystemHealth:
        """Executa todas as verificações de saúde"""
        checks = {}
        overall_status = HealthStatus.HEALTHY
        
        # Executar todas as verificações em paralelo
        for checker in self._health_checkers:
            try:
                result = await checker.check()
                checks[checker.name] = result
                
                # Determinar status geral
                if result.status == HealthStatus.UNHEALTHY:
                    overall_status = HealthStatus.UNHEALTHY
                elif result.status == HealthStatus.DEGRADED and overall_status == HealthStatus.HEALTHY:
                    overall_status = HealthStatus.DEGRADED
                    
            except Exception as e:
                # Se um checker falhar, marcar como unhealthy
                checks[checker.name] = HealthCheckResult(
                    name=checker.name,
                    status=HealthStatus.UNHEALTHY,
                    message=f"Erro na verificação: {str(e)}"
                )
                overall_status = HealthStatus.UNHEALTHY
        
        return SystemHealth(
            status=overall_status,
            timestamp=datetime.utcnow(),
            version=self._settings.app_version,
            uptime_seconds=time.time() - self._start_time,
            checks=checks
        )
    
    async def is_ready(self) -> bool:
        """Verifica se a aplicação está pronta (para readiness probe)"""
        health = await self.get_health()
        return health.status in [HealthStatus.HEALTHY, HealthStatus.DEGRADED]
    
    async def is_alive(self) -> bool:
        """Verifica se a aplicação está viva (para liveness probe)"""
        # Verificação simples - se conseguir executar, está vivo
        try:
            # Teste básico de responsividade
            start = time.time()
            await asyncio.sleep(0.001)  # Simula operação async
            end = time.time()
            
            # Se demorar mais que 5 segundos, pode estar travado
            return (end - start) < 5.0
        except Exception:
            return False
    
    async def get_readiness(self) -> SystemHealth:
        """Retorna status de readiness da aplicação"""
        health = await self.get_health()
        
        # Para readiness, consideramos apenas critical checkers
        # Por simplicidade, usamos o mesmo resultado
        return health
    
    async def get_liveness(self) -> SystemHealth:
        """Retorna status de liveness da aplicação"""
        is_alive = await self.is_alive()
        
        status = HealthStatus.HEALTHY if is_alive else HealthStatus.UNHEALTHY
        
        return SystemHealth(
            status=status,
            timestamp=datetime.utcnow(),
            version=self._settings.app_version,
            uptime_seconds=time.time() - self._start_time,
            checks={}  # Liveness não precisa de checks detalhados
        )