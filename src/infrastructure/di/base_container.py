from abc import ABC, abstractmethod

class DIContainer(ABC):
    @abstractmethod
    def register_dependencies(self):
        """Registra todas as dependências do contexto"""
        pass
    
    @abstractmethod
    def get_routes(self):
        """Retorna as rotas do contexto"""
        pass