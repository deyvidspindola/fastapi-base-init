from enum import Enum
from dataclasses import dataclass
from typing import Dict, Any, Optional
from datetime import datetime

class HealthStatus(Enum):
    HEALTHY = "healthy"
    UNHEALTHY = "unhealthy"
    DEGRADED = "degraded"

@dataclass
class HealthCheckResult:
    name: str
    status: HealthStatus
    message: str = ""
    details: Optional[Dict[str, Any]] = None
    response_time_ms: float = 0.0

@dataclass
class SystemHealth:
    status: HealthStatus
    timestamp: datetime
    version: str
    uptime_seconds: float
    checks: Dict[str, HealthCheckResult]
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "status": self.status.value,
            "timestamp": self.timestamp.isoformat(),
            "version": self.version,
            "uptime_seconds": self.uptime_seconds,
            "checks": {
                name: {
                    "status": check.status.value,
                    "message": check.message,
                    "details": check.details,
                    "response_time_ms": check.response_time_ms
                } 
                for name, check in self.checks.items()
            }
        }