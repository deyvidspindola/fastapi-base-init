from fastapi import APIRouter, Response, status
from src.application.use_cases.get_health_use_case import GetHealthUseCase
from src.application.use_cases.check_readiness_use_case import CheckReadinessUseCase
from src.application.use_cases.check_liveness_use_case import CheckLivenessUseCase
from src.domain.entities.health import HealthStatus

class HealthController:
    """Controller para endpoints de health check"""
    
    def __init__(
        self, 
        get_health_use_case: GetHealthUseCase,
        check_readiness_use_case: CheckReadinessUseCase,
        check_liveness_use_case: CheckLivenessUseCase
    ):
        self._get_health_use_case = get_health_use_case
        self._check_readiness_use_case = check_readiness_use_case
        self._check_liveness_use_case = check_liveness_use_case
    
    async def get_health(self, response: Response):
        """Endpoint principal de health check"""
        health = await self._get_health_use_case.execute()
        
        # Definir status HTTP baseado na saúde
        if health.status == HealthStatus.UNHEALTHY:
            response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
        elif health.status == HealthStatus.DEGRADED:
            response.status_code = status.HTTP_200_OK  # Ainda funcional
        else:
            response.status_code = status.HTTP_200_OK
        
        return health.to_dict()
    
    async def get_readiness(self, response: Response):
        """Endpoint para readiness probe (Kubernetes)"""
        health = await self._check_readiness_use_case.execute()
        is_ready = health.is_ready()
        
        if not is_ready:
            response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
            return {"ready": False, "message": "Service not ready"}
        
        response.status_code = status.HTTP_200_OK
        return {"ready": True, "message": "Service is ready"}
    
    async def get_liveness(self, response: Response):
        """Endpoint para liveness probe (Kubernetes)"""
        health = await self._check_liveness_use_case.execute()
        is_alive = health.is_alive()
        
        if not is_alive:
            response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
            return {"alive": False, "message": "Service not responding"}
        
        response.status_code = status.HTTP_200_OK
        return {"alive": True, "message": "Service is alive"}