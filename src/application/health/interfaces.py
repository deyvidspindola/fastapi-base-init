from abc import ABC, abstractmethod
from src.application.health.models import HealthCheckResult

class IHealthChecker(ABC):
    """Interface para verificadores de saúde"""
    
    @abstractmethod
    async def check(self) -> HealthCheckResult:
        """Executa verificação de saúde"""
        pass
    
    @property
    @abstractmethod
    def name(self) -> str:
        """Nome do verificador"""
        pass