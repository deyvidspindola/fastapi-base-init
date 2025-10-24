# Configuração de Ambientes

## 📁 Arquivos de Ambiente

- `.env` - Configuração padrão
- `.env.development` - Desenvolvimento
- `.env.production` - Produção
- `.env.test` - Testes

## 🔧 Variáveis da API

```bash
# Informações da API
APP_NAME=Nome da API
APP_VERSION=1.0.0
APP_DESCRIPTION=Descrição da API

# Autenticação
SECRET_KEY=sua_chave_secreta
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Logs
LOG_LEVEL=INFO  # DEBUG, INFO, WARNING, ERROR
```

## 🚀 Como Usar

```bash
# Desenvolvimento
cp .env.development .env

# Produção  
cp .env.production .env

# Docker
docker-compose up
```

## ✅ Vantagens

- ✅ Configuração flexível por ambiente
- ✅ Fácil deploy em diferentes ambientes
- ✅ Segurança (secrets não no código)
- ✅ Configuração da API dinâmica
- ✅ Logs configuráveis por ambiente