from fastapi import APIRouter, Response, Depends
from src.presentation.http.controllers.health_controller import HealthController

# Dependency injection será configurada no container
def get_health_controller() -> HealthController:
    # Será implementado no container
    pass

router = APIRouter(prefix="/health", tags=["health"])

@router.get("/")
async def health_check(response: Response, controller: HealthController = Depends(get_health_controller)):
    """
    Verificação geral de saúde da aplicação
    
    Retorna:
    - 200: Sistema saudável ou degradado mas funcional
    - 503: Sistema não disponível
    """
    return await controller.get_health(response)

@router.get("/ready")
async def readiness_probe(response: Response, controller: HealthController = Depends(get_health_controller)):
    """
    Readiness probe para Kubernetes
    
    Indica se a aplicação está pronta para receber tráfego
    """
    return await controller.get_readiness(response)

@router.get("/live")
async def liveness_probe(response: Response, controller: HealthController = Depends(get_health_controller)):
    """
    Liveness probe para Kubernetes
    
    Indica se a aplicação está viva e responsiva
    """
    return await controller.get_liveness(response)