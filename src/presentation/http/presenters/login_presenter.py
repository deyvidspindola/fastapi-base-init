from src.application.dtos.login_dto import LoginOutputDTO

class LoginPresenter:
    @staticmethod
    def present_success(output_dto: LoginOutputDTO) -> dict:
        return {
            "access_token": output_dto.access_token,
            "token_type": output_dto.token_type
        }
    
    @staticmethod
    def present_error() -> dict:
        return {"detail": "Usuário ou senha inválidos"}