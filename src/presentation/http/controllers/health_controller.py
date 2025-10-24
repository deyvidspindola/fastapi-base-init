from fastapi import Response, status
from src.application.use_cases.health_use_case import HealthUseCase
from src.domain.entities.health import HealthStatus

class HealthController:
    """Controller simplificado para endpoints de health check"""
    
    def __init__(self, health_use_case: HealthUseCase):
        self._health_use_case = health_use_case
    
    async def get_health(self, response: Response):
        """Endpoint principal de health check"""
        health = await self._health_use_case.get_health()
        
        # Definir status HTTP baseado na saúde
        if health.status == HealthStatus.UNHEALTHY:
            response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
        else:
            response.status_code = status.HTTP_200_OK
        
        return health.to_dict()
    
    async def get_readiness(self, response: Response):
        """Endpoint para readiness probe (Kubernetes)"""
        is_ready = await self._health_use_case.check_readiness()
        
        if not is_ready:
            response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
            return {"ready": False, "message": "Service not ready"}
        
        response.status_code = status.HTTP_200_OK
        return {"ready": True, "message": "Service is ready"}
    
    async def get_liveness(self, response: Response):
        """Endpoint para liveness probe (Kubernetes)"""
        is_alive = await self._health_use_case.check_liveness()
        
        if not is_alive:
            response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
            return {"alive": False, "message": "Service not responding"}
        
        response.status_code = status.HTTP_200_OK
        return {"alive": True, "message": "Service is alive"}