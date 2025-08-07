from modulos.empresas.acceso_datos.empresa_dao import EmpresaDAOPostgres
from modulos.empresas.acceso_datos.dao_factory import EmpresaDAOFactory

class PostgresEmpresaDAOFactory(EmpresaDAOFactory):
    def crear_dao(self):
        return EmpresaDAOPostgres()
