from modulos.empresas.acceso_datos.empresa_dto import EmpresaDTO
from modulos.empresas.acceso_datos.conexion import ConexionDB

conn = ConexionDB().obtener_conexion()

class EmpresaDAOMySQL:
    def guardar(self, empresa_dto):
            with conn.cursor() as cursor:
                sql = """
                    INSERT INTO empresas (nombre, descripcion, calificacion, fecha_creacion)
                    VALUES (%s, %s, %s, %s)
                """
                cursor.execute(sql, (
                    empresa_dto.nombre,
                    empresa_dto.descripcion,
                    empresa_dto.calificacion,
                    empresa_dto.fecha_creacion
                ))
            conn.commit()

    def obtener_todos(self):
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, nombre, descripcion, calificacion, fecha_creacion FROM empresas")
            rows = cursor.fetchall()
        return [EmpresaDTO(id=row[0], nombre=row[1], descripcion=row[2], calificacion=row[3], fecha_creacion=row[4]) for row in rows]

    def obtener_por_id(self, id):
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, nombre, descripcion, calificacion, fecha_creacion FROM empresas WHERE id = %s", (id,))
            row = cursor.fetchone()
        if row:
            return EmpresaDTO(id=row[0], nombre=row[1], descripcion=row[2], calificacion=row[3], fecha_creacion=row[4])
        return None

    def actualizar(self, empresa_dto):
        with conn.cursor() as cursor:
            sql = """
                UPDATE empresas
                SET nombre = %s, descripcion = %s, calificacion = %s
                WHERE id = %s
            """
            cursor.execute(sql, (
                empresa_dto.nombre,
                empresa_dto.descripcion,
                empresa_dto.calificacion,
                empresa_dto.id
            ))
        conn.commit()

    def eliminar(self, id):
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM empresas WHERE id = %s", (id,))
        conn.commit()


class EmpresaDAOPostgres:
    def guardar(self, empresa_dto):
        with conn.cursor() as cursor:
            sql = """
                INSERT INTO empresas (nombre, descripcion, calificacion, fecha_creacion)
                VALUES (%s, %s, %s, %s)
            """
            cursor.execute(sql, (
                empresa_dto.nombre,
                empresa_dto.descripcion,
                empresa_dto.calificacion,
                empresa_dto.fecha_creacion
            ))
        conn.commit()

    def obtener_todos(self):
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, nombre, descripcion, calificacion, fecha_creacion FROM empresas")
            rows = cursor.fetchall()
        return [EmpresaDTO(id=row[0], nombre=row[1], descripcion=row[2], calificacion=row[3], fecha_creacion=row[4]) for row in rows]

    def obtener_por_id(self, id):
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, nombre, descripcion, calificacion, fecha_creacion FROM empresas WHERE id = %s", (id,))
            row = cursor.fetchone()
        if row:
            return EmpresaDTO(id=row[0], nombre=row[1], descripcion=row[2], calificacion=row[3], fecha_creacion=row[4])
        return None

    def actualizar(self, empresa_dto):
        with conn.cursor() as cursor:
            sql = """
                UPDATE empresas
                SET nombre = %s, descripcion = %s, calificacion = %s
                WHERE id = %s
            """
            cursor.execute(sql, (
                empresa_dto.nombre,
                empresa_dto.descripcion,
                empresa_dto.calificacion,
                empresa_dto.id
            ))
        conn.commit()

    def eliminar(self, id):
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM empresas WHERE id = %s", (id,))
        conn.commit()
