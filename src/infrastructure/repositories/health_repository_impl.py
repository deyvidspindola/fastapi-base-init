from typing import List
from src.domain.entities.health import SystemHealth
from src.domain.interfaces.health_interfaces import IHealthRepository


class InMemoryHealthRepository(IHealthRepository):
    """Implementação em memória do repositório de saúde"""
    
    def __init__(self):
        self._health_history: List[SystemHealth] = []
        self._max_history = 100  # Máximo de entradas no histórico
    
    async def save_health_check(self, health: SystemHealth) -> None:
        """Salva resultado de verificação de saúde"""
        self._health_history.append(health)
        
        # Manter apenas as últimas N entradas
        if len(self._health_history) > self._max_history:
            self._health_history = self._health_history[-self._max_history:]
    
    async def get_health_history(self, limit: int = 10) -> List[SystemHealth]:
        """Recupera histórico de verificações"""
        return self._health_history[-limit:]