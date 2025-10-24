# Estrutura de Testes - FastAPI Clean Architecture

## 📁 Organização dos Testes

```
tests/
├── conftest.py              # Fixtures globais
├── unit/                    # Testes unitários (isolados)
│   ├── domain/             # Testes das entidades e value objects
│   ├── application/        # Testes dos use cases
│   ├── infrastructure/     # Testes de repositórios e serviços
│   └── presentation/       # Testes de controllers e presenters
├── integration/            # Testes de integração (componentes)
└── e2e/                   # Testes end-to-end (fluxo completo)
```

## 🎯 Tipos de Teste

### **Unit Tests** (tests/unit/)
- Testam componentes isoladamente
- Usam mocks para dependências
- Rápidos de executar
- Focam na lógica de negócio

### **Integration Tests** (tests/integration/) 
- Testam integração entre componentes
- Podem usar banco de dados em memória
- Testam rotas HTTP
- Verificam contratos entre camadas

### **E2E Tests** (tests/e2e/)
- Testam fluxos completos da aplicação
- Simulam cenários reais de usuário
- Mais lentos, mas maior confiança

## 🚀 Como Executar

```bash
# Todos os testes
pytest

# Apenas testes unitários  
pytest tests/unit/

# Apenas testes de integração
pytest tests/integration/

# Com coverage
pytest --cov=src

# Verbose
pytest -v

# Parar no primeiro erro
pytest -x
```

## ✅ Boas Práticas Implementadas

- **Arrange, Act, Assert** pattern
- **Mocks** para isolamento
- **Fixtures** reutilizáveis
- **Parametrização** de testes
- **Markers** para categorização
- **TestClient** para testes HTTP
- **Naming convention** clara