from fastapi import APIRouter, Depends
from src.presentation.http.controllers.auth_controller import AuthController
from src.presentation.http.validators.login_validator import LoginRequest

# Variável global para o controller (será configurada pelo DI)
_auth_controller: AuthController = None

def get_auth_controller() -> AuthController:
    """Obtém controller via DI lazy loading"""
    global _auth_controller
    if _auth_controller is None:
        raise NotImplementedError("Controller não configurado pelo DI")
    return _auth_controller

def set_auth_controller(controller: AuthController):
    """Configura o controller (chamado pelo container DI)"""
    global _auth_controller
    _auth_controller = controller

router = APIRouter(prefix="/auth", tags=["authentication"])

@router.post("/login")
def login(request: LoginRequest, controller: AuthController = Depends(get_auth_controller)):
    return controller.login(request)