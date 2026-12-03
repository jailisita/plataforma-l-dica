"""Rutas REST para autenticación del docente."""

from fastapi import APIRouter, HTTPException, Request, Response, status
from pydantic import BaseModel

from app.rutas.dependencias import DocenteDep, SesionDep
from app.servicios import docentes as servicio_docentes
from app.servicios import reporte as servicio_reporte

router = APIRouter(tags=["Docente"])


class DocenteIngresoEntrada(BaseModel):
    """Credenciales de ingreso del docente."""

    usuario: str
    contrasena: str


@router.post("/api/docente/ingreso")
def ingreso_docente(datos: DocenteIngresoEntrada, request: Request, sesion: SesionDep):
    """Autentica al docente y abre su sesión."""
    docente = servicio_docentes.autenticar(sesion, datos.usuario, datos.contrasena)
    if docente is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales inválidas",
        )
    request.session["docente_id"] = docente.id
    return {"usuario": docente.usuario}


@router.post("/api/docente/salida", status_code=status.HTTP_204_NO_CONTENT)
def salida_docente(request: Request):
    """Cierra la sesión del docente."""
    request.session.pop("docente_id", None)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.get("/api/reporte")
def reporte_progreso(
    docente: DocenteDep, sesion: SesionDep, alias: str | None = None
):
    """Devuelve el reporte de progreso por niño, con filtro opcional por alias."""
    return servicio_reporte.generar_reporte(sesion, alias)
