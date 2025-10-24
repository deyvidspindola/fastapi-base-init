import pytest
from unittest.mock import Mock
from src.domain.exceptions.domain_exceptions import (
    DomainException, ValidationException, BusinessRuleException, 
    EntityNotFoundException, UnauthorizedException, ForbiddenException
)

class TestDomainExceptions:
    def test_domain_exception_should_have_message_and_code(self):
        # Arrange & Act
        exc = DomainException("Test message", "TEST_CODE")
        
        # Assert
        assert exc.message == "Test message"
        assert exc.code == "TEST_CODE"
        assert str(exc) == "Test message"
    
    def test_domain_exception_should_use_class_name_as_default_code(self):
        # Arrange & Act
        exc = DomainException("Test message")
        
        # Assert
        assert exc.code == "DomainException"
    
    def test_validation_exception_should_include_field(self):
        # Arrange & Act
        exc = ValidationException("Invalid email", "email")
        
        # Assert
        assert exc.message == "Invalid email"
        assert exc.field == "email"
        assert exc.code == "VALIDATION_ERROR"
    
    def test_business_rule_exception_should_have_correct_code(self):
        # Arrange & Act
        exc = BusinessRuleException("Business rule violated")
        
        # Assert
        assert exc.message == "Business rule violated"
        assert exc.code == "BUSINESS_RULE_VIOLATION"
    
    def test_entity_not_found_exception_without_id(self):
        # Arrange & Act
        exc = EntityNotFoundException("User")
        
        # Assert
        assert exc.message == "User não encontrado"
        assert exc.code == "ENTITY_NOT_FOUND"
    
    def test_entity_not_found_exception_with_id(self):
        # Arrange & Act
        exc = EntityNotFoundException("User", "123")
        
        # Assert
        assert exc.message == "User não encontrado (ID: 123)"
        assert exc.code == "ENTITY_NOT_FOUND"
    
    def test_unauthorized_exception_default_message(self):
        # Arrange & Act
        exc = UnauthorizedException()
        
        # Assert
        assert exc.message == "Não autorizado"
        assert exc.code == "UNAUTHORIZED"
    
    def test_unauthorized_exception_custom_message(self):
        # Arrange & Act
        exc = UnauthorizedException("Custom unauthorized message")
        
        # Assert
        assert exc.message == "Custom unauthorized message"
        assert exc.code == "UNAUTHORIZED"
    
    def test_forbidden_exception_default_message(self):
        # Arrange & Act
        exc = ForbiddenException()
        
        # Assert
        assert exc.message == "Acesso negado"
        assert exc.code == "FORBIDDEN"