from fastapi import APIRouter, Depends
from src.presentation.http.controllers.auth_controller import AuthController
from src.presentation.http.validators.login_validator import LoginRequest

# Dependency Injection será configurada no main
def get_auth_controller() -> AuthController:
    # Será implementado no bootstrap
    pass

router = APIRouter(prefix="/auth", tags=["authentication"])

@router.post("/login")
def login(request: LoginRequest, controller: AuthController = Depends(get_auth_controller)):
    return controller.login(request)