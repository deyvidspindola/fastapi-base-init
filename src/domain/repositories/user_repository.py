from abc import ABC, abstractmethod
from typing import Optional
from src.domain.entities.user import User

class IUserRepository(ABC):
    @abstractmethod
    def find_by_username(self, username: str) -> Optional[User]:
        pass
    
    @abstractmethod
    def save(self, user: User) -> User:
        pass