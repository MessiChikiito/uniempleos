class EstudianteDTO:
    def __init__(self, id=None, nombres="", apellidos="", correo="", carrera="", semestre=0):
        self.id = id
        self.nombres = nombres
        self.apellidos = apellidos
        self.correo = correo
        self.carrera = carrera
        self.semestre = semestre

    def __str__(self):
        return f"Estudiante(id={self.id}, nombres={self.nombres}, apellidos={self.apellidos}, correo={self.correo}, carrera={self.carrera}, semestre={self.semestre})"
