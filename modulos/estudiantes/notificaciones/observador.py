import logging
from abc import ABC, abstractmethod

# Configurar logging para guardar notificaciones en archivo
logging.basicConfig(
    filename="modulos/estudiantes/logs/notificaciones.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class Observador(ABC):
    @abstractmethod
    def actualizar(self, estudiante):
        pass

class UsuarioNotificador(Observador):
    def actualizar(self, estudiante):
        mensaje = f"[Usuario] Se notificó al estudiante {estudiante.correo} por alguna condición específica."
        print(mensaje)
        logging.info(mensaje)

class AdminNotificador(Observador):
    def actualizar(self, estudiante):
        mensaje = f"[Admin] Atención: Se registró una condición especial para {estudiante.correo}."
        print(mensaje)
        logging.info(mensaje)
