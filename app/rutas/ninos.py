"""Rutas REST para la entrada y sesión de niños."""

from fastapi import APIRouter, HTTPException, Request, Response, status

from app.esquemas import IngresoNinoEntrada, NinoSalida
from app.rutas.dependencias import NinoDep, SesionDep
from app.servicios import ninos as servicio_ninos

router = APIRouter(tags=["Niños"])


@router.get("/api/clases/{codigo}/ninos", response_model=list[NinoSalida])
def listar_ninos(codigo: str, sesion: SesionDep):
    """Lista los niños pertenecientes a la clase indicada."""
    ninos = servicio_ninos.listar_ninos_de_clase(sesion, codigo)
    if ninos is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Clase no encontrada")
    return ninos


@router.post("/api/ingreso", response_model=NinoSalida)
def ingresar(datos: IngresoNinoEntrada, request: Request, sesion: SesionDep):
    """Guarda el avatar elegido y abre la sesión del niño."""
    nino = servicio_ninos.ingresar_nino(sesion, datos.codigo, datos.nino_id, datos.avatar)
    if nino is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Clase o niño no encontrado",
        )
    request.session["nino_id"] = nino.id
    return nino


@router.get("/api/yo", response_model=NinoSalida)
def yo(nino: NinoDep):
    """Devuelve el niño actualmente autenticado en la sesión."""
    return nino


@router.post("/api/salida", status_code=status.HTTP_204_NO_CONTENT)
def salida(request: Request):
    """Cierra la sesión del niño."""
    request.session.pop("nino_id", None)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
