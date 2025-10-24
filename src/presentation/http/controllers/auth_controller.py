from src.application.dtos.login_dto import LoginInputDTO
from src.application.use_cases.login_use_case import LoginUseCase
from src.presentation.http.validators.login_validator import LoginRequest
from src.presentation.http.presenters.login_presenter import LoginPresenter

class AuthController:
    def __init__(self, login_use_case: LoginUseCase):
        self._login_use_case = login_use_case
        self._presenter = LoginPresenter()

    def login(self, request: LoginRequest) -> dict:
        input_dto = LoginInputDTO(username=request.username, password=request.password)
        result = self._login_use_case.execute(input_dto)
        return self._presenter.present_success(result)