import pytest
from unittest.mock import Mock
from src.domain.value_objects.email import Email

class TestEmail:
    def test_should_create_valid_email(self):
        # Arrange & Act
        email = Email("test@example.com")
        
        # Assert
        assert email.value == "test@example.com"
    
    def test_should_raise_error_for_invalid_email(self):
        # Act & Assert
        with pytest.raises(ValueError, match="Email inválido"):
            Email("invalid-email")
    
    @pytest.mark.parametrize("invalid_email", [
        "plainaddress",
        "@missingdomain.com",
        "missing@.com",
        "missing@domain.",
        "spaces @domain.com",
    ])
    def test_should_reject_invalid_email_formats(self, invalid_email):
        # Act & Assert
        with pytest.raises(ValueError):
            Email(invalid_email)