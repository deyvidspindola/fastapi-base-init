from src.infrastructure.di.base_container import DIContainer
from src.infrastructure.config.settings import Settings
from src.application.use_cases.health_use_case import HealthUseCase
from src.infrastructure.health.health_checkers import DatabaseHealthChecker, MemoryHealthChecker
from src.presentation.http.controllers.health_controller import HealthController
from src.presentation.http.routes.health_routes import router as health_router

class HealthContainer(DIContainer):
    def __init__(self, settings: Settings):
        self.settings = settings
        self.register_dependencies()
    
    def register_dependencies(self):
        # Health Checkers
        health_checkers = [
            DatabaseHealthChecker(),
            MemoryHealthChecker()
        ]
        
        # Use Case (centralizado)
        self.health_use_case = HealthUseCase(health_checkers, self.settings)
        
        # Controller
        self.health_controller = HealthController(self.health_use_case)
        
        # Configurar dependency injection para as rotas
        self._setup_route_dependencies()
    
    def _setup_route_dependencies(self):
        import src.presentation.http.routes.health_routes as health_routes_module
        health_routes_module.set_health_controller(self.health_controller)
    
    def get_routes(self):
        return [health_router]