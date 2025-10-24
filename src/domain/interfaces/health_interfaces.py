from abc import ABC, abstractmethod
from src.domain.entities.health import HealthCheckResult


class IHealthChecker(ABC):
    """Interface para verificadores de saúde"""
    
    @property
    @abstractmethod
    def name(self) -> str:
        """Nome do verificador"""
        pass
    
    @abstractmethod
    async def check(self) -> HealthCheckResult:
        """Executa a verificação de saúde"""
        pass