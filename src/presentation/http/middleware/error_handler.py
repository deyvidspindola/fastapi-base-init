import traceback
from datetime import datetime
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.middleware.base import BaseHTTPMiddleware
from loguru import logger

from src.domain.exceptions.domain_exceptions import DomainException, UnauthorizedException, ForbiddenException
from src.presentation.http.models.error_models import ErrorResponse, ValidationErrorResponse

class ErrorHandlingMiddleware(BaseHTTPMiddleware):
    """Middleware para tratamento global de exceções"""
    
    async def dispatch(self, request: Request, call_next):
        try:
            response = await call_next(request)
            return response
        except Exception as exc:
            return await self._handle_exception(request, exc)
    
    async def _handle_exception(self, request: Request, exc: Exception) -> JSONResponse:
        """Trata diferentes tipos de exceções"""
        
        # Log do erro
        logger.error(f"Exception in {request.method} {request.url}: {str(exc)}")
        logger.debug(f"Traceback: {traceback.format_exc()}")
        
        timestamp = datetime.utcnow().isoformat()
        path = str(request.url.path)
        
        # Exceções de domínio (regras de negócio)
        if isinstance(exc, DomainException):
            return await self._handle_domain_exception(exc, timestamp, path)
        
        # Exceções de validação do FastAPI/Pydantic
        if isinstance(exc, RequestValidationError):
            return await self._handle_validation_exception(exc, timestamp, path)
        
        # Exceções HTTP do FastAPI
        if isinstance(exc, HTTPException):
            return await self._handle_http_exception(exc, timestamp, path)
        
        # Exceções não tratadas (erro interno)
        return await self._handle_internal_error(exc, timestamp, path)
    
    async def _handle_domain_exception(self, exc: DomainException, timestamp: str, path: str) -> JSONResponse:
        """Trata exceções de domínio"""
        
        if isinstance(exc, UnauthorizedException):
            status_code = 401
        elif isinstance(exc, ForbiddenException):
            status_code = 403
        else:
            status_code = 400
        
        error_response = ErrorResponse(
            code=exc.code,
            message=exc.message,
            timestamp=timestamp,
            path=path
        )
        
        return JSONResponse(
            status_code=status_code,
            content=error_response.dict()
        )
    
    async def _handle_validation_exception(self, exc: RequestValidationError, timestamp: str, path: str) -> JSONResponse:
        """Trata erros de validação"""
        
        errors = []
        for error in exc.errors():
            errors.append({
                "field": ".".join(str(loc) for loc in error["loc"]),
                "message": error["msg"],
                "type": error["type"]
            })
        
        error_response = ValidationErrorResponse(
            message="Dados inválidos",
            errors=errors,
            timestamp=timestamp,
            path=path
        )
        
        return JSONResponse(
            status_code=422,
            content=error_response.dict()
        )
    
    async def _handle_http_exception(self, exc: HTTPException, timestamp: str, path: str) -> JSONResponse:
        """Trata exceções HTTP do FastAPI"""
        
        error_response = ErrorResponse(
            code=f"HTTP_{exc.status_code}",
            message=exc.detail,
            timestamp=timestamp,
            path=path
        )
        
        return JSONResponse(
            status_code=exc.status_code,
            content=error_response.dict()
        )
    
    async def _handle_internal_error(self, exc: Exception, timestamp: str, path: str) -> JSONResponse:
        """Trata erros internos não mapeados"""
        
        # Log completo do erro interno
        logger.error(f"Internal server error: {exc}")
        logger.error(f"Full traceback: {traceback.format_exc()}")
        
        # Em produção, não expor detalhes do erro interno
        error_response = ErrorResponse(
            code="INTERNAL_SERVER_ERROR",
            message="Erro interno do servidor",
            timestamp=timestamp,
            path=path
        )
        
        return JSONResponse(
            status_code=500,
            content=error_response.dict()
        )