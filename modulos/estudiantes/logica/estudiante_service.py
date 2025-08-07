import json
from fastapi import APIRouter, Request, HTTPException
from modulos.estudiantes.acceso_datos.get_factory import obtener_fabrica
from modulos.estudiantes.acceso_datos.estudiante_dto import EstudianteDTO

dao = obtener_fabrica()
router = APIRouter()

@router.post("/")
async def crear_estudiante(req: Request):
    data = await req.json()
    estudiante = EstudianteDTO(
        nombres=data["nombres"],
        apellidos=data["apellidos"],
        correo=data["correo"],
        carrera=data["carrera"],
        semestre=int(data["semestre"])
    )
    dao.guardar(estudiante)
    return {"mensaje": "Estudiante almacenado correctamente."}

@router.get("/")
def obtener_estudiantes():
    return [e.__dict__ for e in dao.obtener_todos()]

@router.get("/{id}")
def obtener_estudiante(id: int):
    estudiante = dao.obtener_por_id(id)
    if not estudiante:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    return estudiante.__dict__

@router.put("/{id}")
async def actualizar_estudiante(id: int, req: Request):
    data = await req.json()
    actualizado = EstudianteDTO(
        id=id,
        nombres=data["nombres"],
        apellidos=data["apellidos"],
        correo=data["correo"],
        carrera=data["carrera"],
        semestre=int(data["semestre"])
    )
    dao.actualizar(id, actualizado)
    return {"mensaje": "Estudiante actualizado"}

@router.delete("/{id}")
def eliminar_estudiante(id: int):
    dao.eliminar(id)
    return {"mensaje": "Estudiante eliminado"}
