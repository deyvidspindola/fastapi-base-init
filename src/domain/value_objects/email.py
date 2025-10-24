from dataclasses import dataclass
import re

@dataclass
class Email:
    value: str
    
    def __post_init__(self):
        if not self._is_valid_email():
            raise ValueError("Email inválido")
    
    def _is_valid_email(self) -> bool:
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, self.value) is not None