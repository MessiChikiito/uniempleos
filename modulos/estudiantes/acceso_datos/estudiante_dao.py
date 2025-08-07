import pymysql.cursors
from modulos.estudiantes.acceso_datos.estudiante_dto import EstudianteDTO
from modulos.estudiantes.acceso_datos.conexion import ConexionDB

class EstudianteDAOMySQL:
    def __init__(self):
        self.conn = ConexionDB().obtener_conexion()

    def guardar(self, estudiante: EstudianteDTO):
        try:
            with self.conn.cursor() as c:
                sql = "INSERT INTO estudiantes (nombres, apellidos, correo, carrera, semestre) VALUES (%s, %s, %s, %s, %s)"
                c.execute(sql, (
                    estudiante.nombres,
                    estudiante.apellidos,
                    estudiante.correo,
                    estudiante.carrera,
                    estudiante.semestre
                ))
            self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            raise e

    def obtener_todos(self):
        try:
            with self.conn.cursor() as c:
                c.execute("SELECT * FROM estudiantes")
                rows = c.fetchall()
                return [EstudianteDTO(*row) for row in rows]
        except Exception as e:
            raise e

    def obtener_por_id(self, id):
        try:
            with self.conn.cursor() as c:
                c.execute("SELECT * FROM estudiantes WHERE id = %s", (id,))
                row = c.fetchone()
                return EstudianteDTO(*row) if row else None
        except Exception as e:
            raise e

    def actualizar(self, id, estudiante: EstudianteDTO):
        try:
            with self.conn.cursor() as c:
                sql = "UPDATE estudiantes SET nombres=%s, apellidos=%s, correo=%s, carrera=%s, semestre=%s WHERE id=%s"
                c.execute(sql, (
                    estudiante.nombres,
                    estudiante.apellidos,
                    estudiante.correo,
                    estudiante.carrera,
                    estudiante.semestre,
                    id
                ))
            self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            raise e

    def eliminar(self, id):
        try:
            with self.conn.cursor() as c:
                c.execute("DELETE FROM estudiantes WHERE id=%s", (id,))
            self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            raise e
