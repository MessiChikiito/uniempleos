import logging
from abc import ABC, abstractmethod

logging.basicConfig(
    filename="modulos/empresas/logs/notificaciones.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class Observador(ABC):
    @abstractmethod
    def actualizar(self, empresa):
        pass

class UsuarioNotificador(Observador):
    def actualizar(self, empresa):
        mensaje = f"[Usuario] Se notificó sobre la empresa '{empresa.nombre}' con calificación baja."
        print(mensaje)
        logging.info(mensaje)

class AdminNotificador(Observador):
    def actualizar(self, empresa):
        mensaje = f"[Admin] Alerta: Empresa '{empresa.nombre}' recibió calificación baja de {empresa.calificacion}."
        print(mensaje)
        logging.info(mensaje)
