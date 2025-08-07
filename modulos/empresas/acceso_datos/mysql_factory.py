from modulos.empresas.acceso_datos.empresa_dao import EmpresaDAOMySQL
from modulos.empresas.acceso_datos.dao_factory import EmpresaDAOFactory

class MySQLEmpresaDAOFactory(EmpresaDAOFactory):
    def crear_dao(self):
        return EmpresaDAOMySQL()
