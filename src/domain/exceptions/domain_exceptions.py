from abc import ABC
from typing import Optional

class DomainException(Exception, ABC):
    """Exceção base do domínio"""
    def __init__(self, message: str, code: str = None):
        self.message = message
        self.code = code or self.__class__.__name__
        super().__init__(self.message)

class ValidationException(DomainException):
    """Exceção para erros de validação de domínio"""
    def __init__(self, message: str, field: str = None):
        self.field = field
        super().__init__(message, "VALIDATION_ERROR")

class BusinessRuleException(DomainException):
    """Exceção para violações de regras de negócio"""
    def __init__(self, message: str):
        super().__init__(message, "BUSINESS_RULE_VIOLATION")

class EntityNotFoundException(DomainException):
    """Exceção quando uma entidade não é encontrada"""
    def __init__(self, entity_name: str, entity_id: str = None):
        message = f"{entity_name} não encontrado"
        if entity_id:
            message += f" (ID: {entity_id})"
        super().__init__(message, "ENTITY_NOT_FOUND")

class UnauthorizedException(DomainException):
    """Exceção para falhas de autenticação"""
    def __init__(self, message: str = "Não autorizado"):
        super().__init__(message, "UNAUTHORIZED")

class ForbiddenException(DomainException):
    """Exceção para falta de permissões"""
    def __init__(self, message: str = "Acesso negado"):
        super().__init__(message, "FORBIDDEN")