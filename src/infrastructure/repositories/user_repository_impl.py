from typing import Optional
from src.domain.entities.user import User
from src.domain.repositories.user_repository import IUserRepository

class InMemoryUserRepository(IUserRepository):
    def __init__(self):
        # Mock data para exemplo
        self._users = [
            User(username="admin", password_hash="admin", is_active=True)
        ]

    def find_by_username(self, username: str) -> Optional[User]:
        for user in self._users:
            if user.username == username:
                return user
        return None
    
    def save(self, user: User) -> User:
        self._users.append(user)
        return user