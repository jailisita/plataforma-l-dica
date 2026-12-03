"""Lógica de negocio para la pantalla de juego y registro de intentos."""

from sqlmodel import Session, select

from app.esquemas import (
    ActividadJuegoSalida,
    IntentoEntrada,
    IntentoSalida,
    PreguntaJuegoSalida,
    RespuestaSalida,
)
from app.modelos import Actividad, Intento, Pregunta
from app.servicios import mecanica


def obtener_actividad_para_jugar(sesion: Session, actividad_id: int) -> ActividadJuegoSalida | None:
    """Devuelve la actividad y sus preguntas sin la respuesta correcta."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None
    preguntas = sesion.exec(
        select(Pregunta).where(Pregunta.actividad_id == actividad_id).order_by(Pregunta.id)
    ).all()
    return ActividadJuegoSalida(
        id=actividad.id,
        titulo=actividad.titulo,
        descripcion=actividad.descripcion,
        preguntas=[
            PreguntaJuegoSalida(id=p.id, enunciado=p.enunciado, opciones=p.opciones)
            for p in preguntas
        ],
    )


def evaluar_respuesta(
    sesion: Session, actividad_id: int, pregunta_id: int, respuesta: str
) -> RespuestaSalida | None:
    """Verifica en el servidor si la respuesta elegida es correcta."""
    pregunta = sesion.get(Pregunta, pregunta_id)
    if pregunta is None or pregunta.actividad_id != actividad_id:
        return None
    return RespuestaSalida(
        correcta=respuesta == pregunta.respuesta_correcta,
        respuesta_correcta=pregunta.respuesta_correcta,
    )


def registrar_intento(
    sesion: Session, nino_id: int, datos: IntentoEntrada
) -> IntentoSalida | None:
    """Guarda un intento en hora de Colombia y devuelve su resumen con porcentaje."""
    actividad = sesion.get(Actividad, datos.actividad_id)
    if actividad is None:
        return None
    intento = Intento(
        nino_id=nino_id,
        actividad_id=datos.actividad_id,
        aciertos=datos.aciertos,
        total=datos.total,
        duracion_segundos=datos.duracion_segundos,
    )
    sesion.add(intento)
    sesion.commit()
    sesion.refresh(intento)
    mecanica.al_registrar_intento(sesion, nino_id)
    porcentaje = round((intento.aciertos / intento.total) * 100)
    return IntentoSalida(
        id=intento.id,
        actividad_id=intento.actividad_id,
        aciertos=intento.aciertos,
        total=intento.total,
        porcentaje=porcentaje,
        fecha=intento.fecha,
    )
