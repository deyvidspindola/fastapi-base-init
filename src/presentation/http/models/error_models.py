from typing import Dict, Any
from pydantic import BaseModel

class ErrorResponse(BaseModel):
    """Modelo padronizado para respostas de erro"""
    error: bool = True
    code: str
    message: str
    details: Dict[str, Any] = None
    timestamp: str
    path: str

class ValidationErrorResponse(BaseModel):
    """Modelo para erros de validação"""
    error: bool = True
    code: str = "VALIDATION_ERROR"
    message: str
    errors: list[Dict[str, Any]]
    timestamp: str
    path: str