from enum import Enum
from dataclasses import dataclass
from typing import Dict, Any, Optional
from datetime import datetime


class HealthStatus(Enum):
    """Status de saúde do sistema"""
    HEALTHY = "healthy"
    UNHEALTHY = "unhealthy" 
    DEGRADED = "degraded"


@dataclass
class HealthCheckResult:
    """Resultado de uma verificação individual de saúde"""
    name: str
    status: HealthStatus
    message: str = ""
    details: Optional[Dict[str, Any]] = None
    response_time_ms: float = 0.0
    
    def is_healthy(self) -> bool:
        """Verifica se este check está saudável"""
        return self.status == HealthStatus.HEALTHY
    
    def is_critical(self) -> bool:
        """Verifica se este check é crítico para o funcionamento"""
        return self.status == HealthStatus.UNHEALTHY


@dataclass
class SystemHealth:
    """Estado geral de saúde do sistema"""
    status: HealthStatus
    timestamp: datetime
    version: str
    uptime_seconds: float
    checks: Dict[str, HealthCheckResult]
    
    def is_ready(self) -> bool:
        """Verifica se o sistema está pronto (readiness)"""
        # Sistema está pronto se não há checks críticos falhando
        critical_failures = [
            check for check in self.checks.values() 
            if check.is_critical()
        ]
        return len(critical_failures) == 0
    
    def is_alive(self) -> bool:
        """Verifica se o sistema está vivo (liveness)"""
        # Sistema está vivo se conseguiu executar as verificações
        return self.status != HealthStatus.UNHEALTHY
    
    def to_dict(self) -> Dict[str, Any]:
        """Converte para dicionário para serialização"""
        return {
            "status": self.status.value,
            "timestamp": self.timestamp.isoformat(),
            "version": self.version,
            "uptime_seconds": self.uptime_seconds,
            "checks": {
                name: {
                    "status": check.status.value,
                    "message": check.message,
                    "response_time_ms": check.response_time_ms,
                    "details": check.details
                }
                for name, check in self.checks.items()
            }
        }