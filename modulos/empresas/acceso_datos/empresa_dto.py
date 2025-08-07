from datetime import datetime

class EmpresaDTO:
    def __init__(self, id=None, nombre="", descripcion="", calificacion=0, fecha_creacion=None):
        self.id = id
        self.nombre = nombre
        self.descripcion = descripcion
        self.calificacion = calificacion
        self.fecha_creacion = fecha_creacion or datetime.now()

    def __str__(self):
        return (f"EmpresaDTO(id={self.id}, nombre='{self.nombre}', descripcion='{self.descripcion}', calificacion={self.calificacion}, fecha_creacion={self.fecha_creacion})")
