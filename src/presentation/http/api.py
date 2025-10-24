from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.infrastructure.config.settings import setup_logging, get_settings
from src.infrastructure.di.application_container import ApplicationContainer
from src.presentation.http.middleware.error_handler import ErrorHandlingMiddleware
from src.presentation.http.middleware.security import SecurityMiddleware
from src.presentation.http.middleware.rate_limit import RateLimitMiddleware

def create_app() -> FastAPI:
    setup_logging()
    settings = get_settings()
    
    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description=settings.app_description
    )
    
    # Middleware de segurança (ordem importa!)
    app.add_middleware(ErrorHandlingMiddleware)
    app.add_middleware(SecurityMiddleware)
    app.add_middleware(RateLimitMiddleware, requests_per_minute=settings.rate_limit_requests_per_minute)
    
    # CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Configurar dependency injection e registrar rotas
    container = ApplicationContainer()
    for router in container.get_all_routes():
        app.include_router(router)
    
    return app