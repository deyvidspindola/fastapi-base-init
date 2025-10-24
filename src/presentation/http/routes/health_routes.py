from fastapi import APIRouter, Response, Depends
from src.presentation.http.controllers.health_controller import HealthController

# Variável global para o controller (será configurada pelo DI)
_health_controller: HealthController = None

def get_health_controller() -> HealthController:
    """Obtém controller via DI lazy loading"""
    global _health_controller
    if _health_controller is None:
        raise NotImplementedError("Controller não configurado pelo DI")
    return _health_controller

def set_health_controller(controller: HealthController):
    """Configura o controller (chamado pelo container DI)"""
    global _health_controller
    _health_controller = controller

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