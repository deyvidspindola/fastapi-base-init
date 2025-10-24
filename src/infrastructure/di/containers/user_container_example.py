# Exemplo de como adicionar novos contextos
from src.infrastructure.di.base_container import DIContainer
from src.infrastructure.config.settings import Settings
from fastapi import APIRouter

# Exemplo: UserContainer para operações de usuário
class UserContainer(DIContainer):
    def __init__(self, settings: Settings):
        self.settings = settings
        self.register_dependencies()
    
    def register_dependencies(self):
        # Aqui você registraria:
        # - UserRepository
        # - CreateUserUseCase, UpdateUserUseCase, etc.
        # - UserController
        pass
    
    def get_routes(self):
        # Retornaria as rotas relacionadas a usuários
        router = APIRouter(prefix="/users", tags=["users"])
        
        @router.get("/")
        def list_users():
            return {"message": "Lista de usuários"}
        
        return [router]

# Para usar: apenas adicione no ApplicationContainer