from dataclasses import dataclass
from typing import Optional

@dataclass
class User:
    username: str
    password_hash: str
    is_active: bool = True
    
    def verify_password(self, plain_password: str) -> bool:
        # Simplificado para exemplo - em produção usar bcrypt
        return self.password_hash == plain_password
    
    def is_user_active(self) -> bool:
        return self.is_active