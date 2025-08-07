from modulos.estudiantes.configuracion.config import cargar_configuracion
from modulos.estudiantes.acceso_datos.estudiante_dao import EstudianteDAOMySQL  # Solo MySQL por ahora

def obtener_fabrica():
    return EstudianteDAOMySQL()
