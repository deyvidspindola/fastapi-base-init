# Como adicionar um novo contexto ao projeto

## 1. Criar o Container do Contexto
# Crie src/infrastructure/di/containers/seu_contexto_container.py

## 2. Implementar as camadas:
# - Domain: entities, repositories interfaces
# - Application: use_cases, dtos
# - Infrastructure: repository implementations
# - Presentation: controllers, routes, presenters

## 3. Registrar no ApplicationContainer
# Adicione em src/infrastructure/di/application_container.py:
# self.containers.append(SeuContextoContainer(self.settings))

## Exemplo de estrutura para contexto "Products":
# src/domain/entities/product.py
# src/application/use_cases/create_product_use_case.py
# src/infrastructure/repositories/product_repository_impl.py
# src/presentation/http/controllers/product_controller.py
# src/infrastructure/di/containers/product_container.py

## Vantagens:
# ✅ Cada contexto é isolado
# ✅ Main.py permanece limpo
# ✅ Fácil de testar individualmente
# ✅ Segue Single Responsibility Principle
# ✅ Escalável