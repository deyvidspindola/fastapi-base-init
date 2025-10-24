import time
import asyncio
from src.domain.interfaces.health_interfaces import IHealthChecker
from src.domain.entities.health import HealthCheckResult, HealthStatus

class DatabaseHealthChecker(IHealthChecker):
    """Verificador de saúde do banco de dados"""
    
    @property
    def name(self) -> str:
        return "database"
    
    async def check(self) -> HealthCheckResult:
        start_time = time.time()
        
        try:
            # Simular verificação de banco (substituir por conexão real)
            await asyncio.sleep(0.01)  # Simula latência
            
            # Em uma implementação real, seria algo como:
            # await self.db_connection.execute("SELECT 1")
            
            response_time = (time.time() - start_time) * 1000
            
            if response_time > 1000:  # Se demorar mais que 1s
                return HealthCheckResult(
                    name=self.name,
                    status=HealthStatus.DEGRADED,
                    message="Banco de dados lento",
                    response_time_ms=response_time,
                    details={"threshold_ms": 1000}
                )
            
            return HealthCheckResult(
                name=self.name,
                status=HealthStatus.HEALTHY,
                message="Banco de dados operacional",
                response_time_ms=response_time
            )
            
        except Exception as e:
            return HealthCheckResult(
                name=self.name,
                status=HealthStatus.UNHEALTHY,
                message=f"Falha na conexão: {str(e)}",
                response_time_ms=(time.time() - start_time) * 1000
            )

class MemoryHealthChecker(IHealthChecker):
    """Verificador de uso de memória"""
    
    @property
    def name(self) -> str:
        return "memory"
    
    async def check(self) -> HealthCheckResult:
        try:
            import psutil
            
            memory = psutil.virtual_memory()
            memory_percent = memory.percent
            
            details = {
                "used_percent": memory_percent,
                "available_bytes": memory.available,
                "total_bytes": memory.total
            }
            
            if memory_percent > 90:
                return HealthCheckResult(
                    name=self.name,
                    status=HealthStatus.UNHEALTHY,
                    message="Uso de memória crítico",
                    details=details
                )
            elif memory_percent > 75:
                return HealthCheckResult(
                    name=self.name,
                    status=HealthStatus.DEGRADED,
                    message="Uso de memória alto",
                    details=details
                )
            
            return HealthCheckResult(
                name=self.name,
                status=HealthStatus.HEALTHY,
                message="Uso de memória normal",
                details=details
            )
            
        except ImportError:
            # psutil não disponível, retornar status básico
            return HealthCheckResult(
                name=self.name,
                status=HealthStatus.HEALTHY,
                message="Verificação de memória não disponível (psutil não instalado)"
            )
        except Exception as e:
            return HealthCheckResult(
                name=self.name,
                status=HealthStatus.UNHEALTHY,
                message=f"Erro na verificação de memória: {str(e)}"
            )