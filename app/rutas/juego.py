"""Rutas REST para jugar actividades y registrar intentos."""

from fastapi import APIRouter, HTTPException, status

from app.esquemas import (
    ActividadJuegoSalida,
    IntentoEntrada,
    IntentoSalida,
    RespuestaEntrada,
    RespuestaSalida,
)
from app.rutas.dependencias import NinoDep, SesionDep
from app.servicios import juego as servicio_juego
from app.servicios import mecanica as servicio_mecanica

router = APIRouter(tags=["Juego"])


@router.get("/api/actividades/{actividad_id}/jugar", response_model=ActividadJuegoSalida)
def jugar_actividad(actividad_id: int, nino: NinoDep, sesion: SesionDep):
    """Entrega las preguntas de una actividad sin exponer la respuesta correcta."""
    actividad = servicio_juego.obtener_actividad_para_jugar(sesion, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Actividad no encontrada")
    return actividad


@router.post("/api/actividades/{actividad_id}/respuestas", response_model=RespuestaSalida)
def responder_pregunta(
    actividad_id: int, datos: RespuestaEntrada, nino: NinoDep, sesion: SesionDep
):
    """Evalúa una respuesta en el servidor y devuelve retroalimentación inmediata."""
    resultado = servicio_juego.evaluar_respuesta(
        sesion, actividad_id, datos.pregunta_id, datos.respuesta
    )
    if resultado is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Pregunta no encontrada")
    return resultado


@router.post(
    "/api/intentos", response_model=IntentoSalida, status_code=status.HTTP_201_CREATED
)
def crear_intento(datos: IntentoEntrada, nino: NinoDep, sesion: SesionDep):
    """Registra el intento del niño autenticado al finalizar una actividad."""
    intento = servicio_juego.registrar_intento(sesion, nino.id, datos)
    if intento is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Actividad no encontrada")
    return intento


@router.get("/api/progreso")
def obtener_progreso(nino: NinoDep, sesion: SesionDep):
    """Devuelve el progreso del niño en las misiones e insignias."""
    return servicio_mecanica.progreso(sesion, nino.id)
