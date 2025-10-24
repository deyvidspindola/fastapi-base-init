from typing import List
from src.infrastructure.di.base_container import DIContainer
from src.infrastructure.di.containers.auth_container import AuthContainer
from src.infrastructure.di.containers.health_container import HealthContainer
from src.infrastructure.config.settings import Settings

class ApplicationContainer:
    def __init__(self):
        self.settings = Settings()
        self.containers: List[DIContainer] = []
        self._register_containers()
    
    def _register_containers(self):
        # Registrar todos os containers de contexto
        self.containers.append(AuthContainer(self.settings))
        self.containers.append(HealthContainer(self.settings))
        
        # Futuramente: UserContainer, ProductContainer, etc.
    
    def get_all_routes(self):
        routes = []
        for container in self.containers:
            routes.extend(container.get_routes())
        return routes