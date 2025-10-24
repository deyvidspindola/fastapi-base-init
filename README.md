# FastAPI Clean Architecture

Uma API base em Python seguindo os princípios da Clean Architecture, pronta para ser usada como esqueleto em novos projetos.

## 🏗️ Arquitetura

```
src/
├── domain/                     # Regras de negócio (núcleo)
│   ├── entities/              # Entidades de domínio
│   ├── value_objects/         # Objetos de valor
│   ├── repositories/          # Interfaces de repositório
│   └── services/              # Serviços de domínio
├── application/               # Casos de uso
│   ├── use_cases/            # Casos de uso
│   ├── dtos/                 # Objetos de transferência
│   └── services/             # Interfaces de serviços
├── infrastructure/           # Implementações externas
│   ├── repositories/         # Implementações de repositório
│   ├── external_services/    # Serviços externos (JWT, etc)
│   ├── config/              # Configurações
│   └── di/                  # Injeção de dependência
└── presentation/            # Interface HTTP
    └── http/
        ├── controllers/     # Controladores
        ├── routes/         # Rotas
        ├── presenters/     # Formatadores de resposta
        └── validators/     # Validadores de entrada
```

## 🚀 Funcionalidades

- ✅ **Clean Architecture** - Separação clara de responsabilidades
- ✅ **Autenticação JWT** - Sistema completo de login/token
- ✅ **Validação de Dados** - Pydantic para validação robusta
- ✅ **Logs Estruturados** - Loguru com configuração por ambiente
- ✅ **Injeção de Dependência** - Container por contexto
- ✅ **Docker** - Containerização completa
- ✅ **Testes** - Unitários, integração e E2E
- ✅ **Configuração Flexível** - Variáveis de ambiente
- ✅ **Documentação Automática** - Swagger/OpenAPI

## 🛠️ Tecnologias

- **FastAPI** - Framework web moderno e rápido
- **Pydantic** - Validação de dados
- **JWT** - Autenticação stateless
- **Loguru** - Logs estruturados
- **Pytest** - Testes
- **Docker** - Containerização

## 📦 Instalação

### Usando Python Virtual Environment

```bash
# Clonar o projeto
git clone <seu-repo>
cd fastapi-clean-arch

# Criar ambiente virtual
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\\Scripts\\activate  # Windows

# Instalar dependências
pip install -r requirements.txt

# Configurar variáveis de ambiente
cp .env.development .env

# Executar
uvicorn main:app --reload
```

### Usando Docker

```bash
# Construir e executar
docker-compose up --build

# Apenas executar
docker-compose up
```

## ⚙️ Configuração

Configure as variáveis no arquivo `.env`:

```bash
# API
APP_NAME=Minha API
APP_VERSION=1.0.0
APP_DESCRIPTION=Descrição da minha API

# Autenticação
SECRET_KEY=sua_chave_super_secreta
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Logs
LOG_LEVEL=INFO
```

## 🔐 Uso da API

### Login
```bash
curl -X POST "http://localhost:8000/auth/login" \\
  -H "Content-Type: application/json" \\
  -d '{
    "username": "admin",
    "password": "admin"
  }'
```

### Documentação
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🧪 Testes

```bash
# Todos os testes
pytest

# Apenas unitários
pytest tests/unit/

# Com coverage
pytest --cov=src

# Verbose
pytest -v
```

## 📁 Como Adicionar Novos Contextos

1. **Criar estrutura de pastas** para o novo contexto
2. **Implementar as camadas**: Domain → Application → Infrastructure → Presentation
3. **Criar container de DI** em `src/infrastructure/di/containers/`
4. **Registrar no ApplicationContainer**

Exemplo para contexto "Products":

```python
# src/infrastructure/di/containers/product_container.py
class ProductContainer(DIContainer):
    def register_dependencies(self):
        # Suas dependências aqui
        pass

# src/infrastructure/di/application_container.py
def _register_containers(self):
    self.containers.append(AuthContainer(self.settings))
    self.containers.append(ProductContainer(self.settings))  # ← Novo
```

## 🏃‍♂️ Scripts Úteis

```bash
# Rodar API em desenvolvimento
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Rodar testes com coverage
pytest --cov=src --cov-report=html

# Formatar código
black src/ tests/

# Linting
flake8 src/ tests/
```

## 📝 Estrutura de Logs

Os logs são salvos em `logs/app.log` com rotação automática:

```python
from loguru import logger

logger.info("Mensagem de info")
logger.error("Erro na aplicação")
logger.debug("Debug apenas em desenvolvimento")
```

## 🔄 CI/CD

Estrutura pronta para integração com:

- **GitHub Actions**
- **GitLab CI**
- **Jenkins**
- **Docker Hub**

## 📚 Documentação Adicional

- [Como Adicionar Contextos](docs/como-adicionar-contexto.md)
- [Estrutura de Testes](docs/estrutura-testes.md)
- [Configuração de Ambientes](docs/configuracao-ambientes.md)

## 🤝 Contribuição

1. Fork o projeto
2. Crie sua feature branch (`git checkout -b feature/nova-feature`)
3. Commit suas mudanças (`git commit -am 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/nova-feature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

---

**Desenvolvido com ❤️ usando Clean Architecture e FastAPI**