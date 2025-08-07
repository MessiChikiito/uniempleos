from modulos.estudiantes.acceso_datos.estudiante_dao import EstudianteDAOMySQL
from modulos.estudiantes.acceso_datos.dao_factory import EstudianteDAOFactory

class MySQLEstudianteDAOFactory(EstudianteDAOFactory):
    def crear_dao(self):
        return EstudianteDAOMySQL()
