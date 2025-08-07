from fastapi import APIRouter, Request, HTTPException
from modulos.empresas.acceso_datos.get_factory import obtener_fabrica
from modulos.empresas.acceso_datos.empresa_dto import EmpresaDTO
from modulos.empresas.notificaciones.sujeto import EmpresaSubject
from modulos.empresas.notificaciones.observador import UsuarioNotificador, AdminNotificador

dao = obtener_fabrica().crear_dao()
sujeto = EmpresaSubject()
sujeto.agregar_observador(UsuarioNotificador())
sujeto.agregar_observador(AdminNotificador())

router = APIRouter()

@router.post("/")
async def crear_empresa(req: Request):
    data = await req.json()
    empresa = EmpresaDTO(
        nombre=data["nombre"],
        descripcion=data["descripcion"],
        calificacion=int(data["calificacion"])
    )
    dao.guardar(empresa)
    if empresa.calificacion <= 2:
        sujeto.notificar(empresa)
    return {"mensaje": "Empresa almacenada correctamente."}

@router.get("/")
def obtener_empresas():
    return [e.__dict__ for e in dao.obtener_todos()]

@router.get("/{id}")
def obtener_empresa(id: int):
    empresa = dao.obtener_por_id(id)
    if not empresa:
        raise HTTPException(status_code=404, detail="Empresa no encontrada")
    return empresa.__dict__

@router.put("/{id}")
async def actualizar_empresa(id: int, req: Request):
    data = await req.json()
    actualizada = EmpresaDTO(
        id=id,
        nombre=data["nombre"],
        descripcion=data["descripcion"],
        calificacion=int(data["calificacion"])
    )
    dao.actualizar(actualizada)
    return {"mensaje": "Empresa actualizada"}

@router.delete("/{id}")
def eliminar_empresa(id: int):
    dao.eliminar(id)
    return {"mensaje": "Empresa eliminada"}
