from src.application.dtos.login_dto import LoginInputDTO, LoginOutputDTO
from src.domain.repositories.user_repository import IUserRepository
from src.domain.services.user_service import UserService
from src.application.services.token_service import ITokenService
from src.domain.exceptions.domain_exceptions import UnauthorizedException

class LoginUseCase:
    def __init__(self, user_repository: IUserRepository, token_service: ITokenService):
        self._user_repository = user_repository
        self._token_service = token_service
        self._user_service = UserService()

    def execute(self, input_dto: LoginInputDTO) -> LoginOutputDTO:
        user = self._user_repository.find_by_username(input_dto.username)
        
        if not user:
            raise UnauthorizedException("Usuário ou senha inválidos")
            
        if not self._user_service.authenticate_user(user, input_dto.password):
            raise UnauthorizedException("Usuário ou senha inválidos")
            
        token = self._token_service.generate_token({"sub": user.username})
        return LoginOutputDTO(access_token=token)