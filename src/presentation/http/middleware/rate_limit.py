import time
from typing import Dict
from collections import defaultdict
from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware
from loguru import logger

class RateLimitMiddleware(BaseHTTPMiddleware):
    """Middleware simples de rate limiting baseado em IP"""
    
    def __init__(self, app, requests_per_minute: int = 60):
        super().__init__(app)
        self.requests_per_minute = requests_per_minute
        self.requests: Dict[str, list] = defaultdict(list)
    
    async def dispatch(self, request: Request, call_next):
        client_ip = self._get_client_ip(request)
        
        # Verificar rate limit
        if not self._is_allowed(client_ip):
            logger.warning(f"Rate limit exceeded for IP: {client_ip}")
            raise HTTPException(
                status_code=429,
                detail="Muitas requisições. Tente novamente em alguns minutos."
            )
        
        # Registrar a requisição
        self._record_request(client_ip)
        
        return await call_next(request)
    
    def _get_client_ip(self, request: Request) -> str:
        """Obtém o IP real do cliente considerando proxies"""
        forwarded_for = request.headers.get("X-Forwarded-For")
        if forwarded_for:
            return forwarded_for.split(",")[0].strip()
        
        real_ip = request.headers.get("X-Real-IP")
        if real_ip:
            return real_ip
        
        return request.client.host if request.client else "unknown"
    
    def _is_allowed(self, client_ip: str) -> bool:
        """Verifica se o IP pode fazer mais requisições"""
        now = time.time()
        minute_ago = now - 60
        
        # Remove requisições antigas
        self.requests[client_ip] = [
            req_time for req_time in self.requests[client_ip]
            if req_time > minute_ago
        ]
        
        # Verifica limite
        return len(self.requests[client_ip]) < self.requests_per_minute
    
    def _record_request(self, client_ip: str):
        """Registra uma nova requisição"""
        self.requests[client_ip].append(time.time())