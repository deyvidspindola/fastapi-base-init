from datetime import datetime, timedelta
from typing import Optional
from jose import jwt
from src.application.services.token_service import ITokenService
from src.infrastructure.config.settings import Settings

class JWTTokenService(ITokenService):
    def __init__(self, settings: Settings):
        self._secret_key = settings.secret_key
        self._algorithm = settings.algorithm
        self._expire_minutes = settings.access_token_expire_minutes

    def generate_token(self, payload: dict) -> str:
        to_encode = payload.copy()
        expire = datetime.utcnow() + timedelta(minutes=self._expire_minutes)
        to_encode.update({"exp": expire})
        return jwt.encode(to_encode, self._secret_key, algorithm=self._algorithm)

    def verify_token(self, token: str) -> Optional[dict]:
        try:
            payload = jwt.decode(token, self._secret_key, algorithms=[self._algorithm])
            return payload
        except Exception:
            return None