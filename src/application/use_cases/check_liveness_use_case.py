import time
import asyncio
from datetime import datetime
from src.domain.entities.health import SystemHealth, HealthStatus
from src.infrastructure.config.settings import Settings


class CheckLivenessUseCase:
    """Caso de uso para verificar liveness (Kubernetes)"""
    
    def __init__(self, settings: Settings):
        self._settings = settings
        self._start_time = time.time()
    
    async def execute(self) -> SystemHealth:
        """Verifica se a aplicação está viva e responsiva"""
        is_alive = await self._check_application_responsiveness()
        
        status = HealthStatus.HEALTHY if is_alive else HealthStatus.UNHEALTHY
        
        return SystemHealth(
            status=status,
            timestamp=datetime.utcnow(),
            version=self._settings.app_version,
            uptime_seconds=time.time() - self._start_time,
            checks={}  # Liveness não precisa de checks detalhados
        )
    
    async def _check_application_responsiveness(self) -> bool:
        """Verificação simples de responsividade da aplicação"""
        try:
            # Teste básico de responsividade
            start = time.time()
            await asyncio.sleep(0.001)  # Simula operação async mínima
            end = time.time()
            
            # Se demorar mais que 1 segundo para uma operação simples,
            # a aplicação pode estar travada
            return (end - start) < 1.0
        except Exception:
            return False