from src.domain.entities.user import User

class UserService:
    def authenticate_user(self, user: User, password: str) -> bool:
        if not user.is_user_active():
            return False
        return user.verify_password(password)