from dataclasses import dataclass

@dataclass
class LoginInputDTO:
    username: str
    password: str

@dataclass
class LoginOutputDTO:
    access_token: str
    token_type: str = "bearer"