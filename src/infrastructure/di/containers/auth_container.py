from src.infrastructure.di.base_container import DIContainer
from src.infrastructure.config.settings import Settings
from src.infrastructure.repositories.user_repository_impl import InMemoryUserRepository
from src.infrastructure.external_services.jwt_token_service import JWTTokenService
from src.application.use_cases.login_use_case import LoginUseCase
from src.presentation.http.controllers.auth_controller import AuthController
from src.presentation.http.routes.auth_routes import router as auth_router

class AuthContainer(DIContainer):
    def __init__(self, settings: Settings):
        self.settings = settings
        self.register_dependencies()
    
    def register_dependencies(self):
        # Repositories
        self.user_repository = InMemoryUserRepository()
        
        # External Services
        self.token_service = JWTTokenService(self.settings)
        
        # Use Cases
        self.login_use_case = LoginUseCase(self.user_repository, self.token_service)
        
        # Controllers
        self.auth_controller = AuthController(self.login_use_case)
        
        # Configurar dependency injection para as rotas
        self._setup_route_dependencies()
    
    def _setup_route_dependencies(self):
        import src.presentation.http.routes.auth_routes as auth_routes_module
        auth_routes_module.get_auth_controller = lambda: self.auth_controller
    
    def get_routes(self):
        return [auth_router]