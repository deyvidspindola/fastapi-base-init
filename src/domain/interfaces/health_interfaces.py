from abc import ABC, abstractmethod
from src.domain.entities.health import HealthCheckResult, SystemHealth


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


class IHealthRepository(ABC):
    """Interface para persistência de dados de saúde"""
    
    @abstractmethod
    async def save_health_check(self, health: SystemHealth) -> None:
        """Salva resultado de verificação de saúde"""
        pass
    
    @abstractmethod
    async def get_health_history(self, limit: int = 10) -> list[SystemHealth]:
        """Recupera histórico de verificações"""
        pass