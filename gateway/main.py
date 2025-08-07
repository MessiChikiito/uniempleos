from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from modulos.estudiantes.logica.estudiante_service import router as estudiantes_router
from modulos.empresas.logica.producto_service import router as empresas_router

app = FastAPI(title="API Gateway")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(estudiantes_router, prefix="/estudiantes")
app.include_router(empresas_router, prefix="/empresas")
