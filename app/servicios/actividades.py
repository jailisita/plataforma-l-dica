"""Lógica de negocio para la gestión de actividades y preguntas."""

from sqlmodel import Session, delete, select

from app.esquemas import ActividadEntrada, ActividadSalida, PreguntaSalida
from app.modelos import Actividad, Pregunta


def _armar_salida(sesion: Session, actividad: Actividad) -> ActividadSalida:
    preguntas = sesion.exec(
        select(Pregunta).where(Pregunta.actividad_id == actividad.id).order_by(Pregunta.id)
    ).all()
    return ActividadSalida(
        id=actividad.id,
        titulo=actividad.titulo,
        descripcion=actividad.descripcion,
        orden=actividad.orden,
        preguntas=[PreguntaSalida.model_validate(p) for p in preguntas],
    )


def listar_actividades(sesion: Session) -> list[ActividadSalida]:
    """Devuelve todas las actividades ordenadas por su campo orden."""
    actividades = sesion.exec(select(Actividad).order_by(Actividad.orden, Actividad.id)).all()
    return [_armar_salida(sesion, a) for a in actividades]


def obtener_actividad(sesion: Session, actividad_id: int) -> ActividadSalida | None:
    """Busca una actividad por su identificador."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None
    return _armar_salida(sesion, actividad)


def crear_actividad(sesion: Session, datos: ActividadEntrada) -> ActividadSalida:
    """Crea una actividad junto con todas sus preguntas."""
    actividad = Actividad(
        titulo=datos.titulo,
        descripcion=datos.descripcion,
        orden=datos.orden,
    )
    sesion.add(actividad)
    sesion.flush()

    for p in datos.preguntas:
        sesion.add(
            Pregunta(
                enunciado=p.enunciado,
                opciones=p.opciones,
                respuesta_correcta=p.respuesta_correcta,
                actividad_id=actividad.id,
            )
        )
    sesion.commit()
    sesion.refresh(actividad)
    return _armar_salida(sesion, actividad)


def actualizar_actividad(
    sesion: Session, actividad_id: int, datos: ActividadEntrada
) -> ActividadSalida | None:
    """Actualiza una actividad y reemplaza por completo sus preguntas."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None

    actividad.titulo = datos.titulo
    actividad.descripcion = datos.descripcion
    actividad.orden = datos.orden
    sesion.add(actividad)

    sesion.exec(delete(Pregunta).where(Pregunta.actividad_id == actividad_id))
    for p in datos.preguntas:
        sesion.add(
            Pregunta(
                enunciado=p.enunciado,
                opciones=p.opciones,
                respuesta_correcta=p.respuesta_correcta,
                actividad_id=actividad.id,
            )
        )
    sesion.commit()
    sesion.refresh(actividad)
    return _armar_salida(sesion, actividad)


def eliminar_actividad(sesion: Session, actividad_id: int) -> bool:
    """Elimina una actividad y todas sus preguntas asociadas."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return False

    sesion.exec(delete(Pregunta).where(Pregunta.actividad_id == actividad_id))
    sesion.delete(actividad)
    sesion.commit()
    return True
