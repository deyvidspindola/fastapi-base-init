from typing import List
from src.domain.entities.health import SystemHealth
from src.domain.interfaces.health_interfaces import IHealthChecker
from src.application.use_cases.get_health_use_case import GetHealthUseCase


class CheckReadinessUseCase:
    """Caso de uso para verificar readiness (Kubernetes)"""
    
    def __init__(self, get_health_use_case: GetHealthUseCase):
        self._get_health_use_case = get_health_use_case
    
    async def execute(self) -> SystemHealth:
        """Verifica se a aplicação está pronta para receber tráfego"""
        # Para readiness, usamos apenas checkers críticos
        # Por simplicidade, usamos a verificação completa
        health = await self._get_health_use_case.execute()
        
        # O readiness é baseado na lógica de negócio do domain
        # A entidade SystemHealth já sabe como determinar se está pronta
        return health