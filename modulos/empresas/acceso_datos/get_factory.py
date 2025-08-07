from modulos.empresas.configuracion.config import cargar_configuracion
from modulos.empresas.acceso_datos.mysql_factory import MySQLEmpresaDAOFactory
from modulos.empresas.acceso_datos.postgres_factory import PostgresEmpresaDAOFactory

def obtener_fabrica():
    config = cargar_configuracion()
    if config["db_engine"] == "postgres":
        return PostgresEmpresaDAOFactory()
    return MySQLEmpresaDAOFactory()
