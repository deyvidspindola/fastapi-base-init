from src.infrastructure.di.base_container import DIContainer
from src.infrastructure.config.settings import Settings
from src.application.use_cases.get_health_use_case import GetHealthUseCase
from src.application.use_cases.check_readiness_use_case import CheckReadinessUseCase
from src.application.use_cases.check_liveness_use_case import CheckLivenessUseCase
from src.infrastructure.health.health_checkers import DatabaseHealthChecker, MemoryHealthChecker
from src.infrastructure.repositories.health_repository_impl import InMemoryHealthRepository
from src.presentation.http.controllers.health_controller import HealthController
from src.presentation.http.routes.health_routes import router as health_router

class HealthContainer(DIContainer):
    def __init__(self, settings: Settings):
        self.settings = settings
        self.register_dependencies()
    
    def register_dependencies(self):
        # Health Checkers
        self.database_health_checker = DatabaseHealthChecker()
        self.memory_health_checker = MemoryHealthChecker()
        health_checkers = [self.database_health_checker, self.memory_health_checker]
        
        # Repository
        self.health_repository = InMemoryHealthRepository()
        
        # Use Cases
        self.get_health_use_case = GetHealthUseCase(
            health_checkers, 
            self.health_repository, 
            self.settings
        )
        self.check_readiness_use_case = CheckReadinessUseCase(self.get_health_use_case)
        self.check_liveness_use_case = CheckLivenessUseCase(self.settings)
        
        # Controllers
        self.health_controller = HealthController(
            self.get_health_use_case,
            self.check_readiness_use_case,
            self.check_liveness_use_case
        )
        
        # Configurar dependency injection para as rotas
        self._setup_route_dependencies()
    
    def _setup_route_dependencies(self):
        import src.presentation.http.routes.health_routes as health_routes_module
        health_routes_module.get_health_controller = lambda: self.health_controller
    
    def get_routes(self):
        return [health_router]