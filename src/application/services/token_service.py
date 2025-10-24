from abc import ABC, abstractmethod

class ITokenService(ABC):
    @abstractmethod
    def generate_token(self, payload: dict) -> str:
        pass
    
    @abstractmethod
    def verify_token(self, token: str) -> dict:
        pass