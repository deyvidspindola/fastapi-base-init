from src.presentation.http.api import create_app

def bootstrap():
    # Toda a configuração de DI agora está nos containers específicos
    return create_app()

app = bootstrap()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)