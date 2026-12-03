"""Regla de la mecánica Misiones e insignias."""

from sqlmodel import Session, select

from app.modelos import Actividad, InsigniaGanada, Intento, Mision

UMBRAL = 60


def progreso_mision(sesion: Session, nino_id: int, mision_id: int) -> tuple[int, int]:
    """Devuelve (actividades completadas, total de actividades) para una misión."""
    actividades = sesion.exec(
        select(Actividad).where(Actividad.mision_id == mision_id)
    ).all()
    if not actividades:
        return (0, 0)

    actividad_ids = {a.id for a in actividades}
    intentos = sesion.exec(
        select(Intento).where(
            Intento.nino_id == nino_id,
            Intento.actividad_id.in_(actividad_ids),
        )
    ).all()

    completadas = {
        intento.actividad_id
        for intento in intentos
        if intento.total > 0 and (intento.aciertos / intento.total) * 100 >= UMBRAL
    }
    return (len(completadas), len(actividades))


def insignias(sesion: Session, nino_id: int) -> list[int]:
    """Devuelve los id de las misiones cuyas insignias ganó el niño."""
    filas = sesion.exec(
        select(InsigniaGanada).where(InsigniaGanada.nino_id == nino_id).order_by(InsigniaGanada.id)
    ).all()
    return [fila.mision_id for fila in filas]


def otorgar_insignias(sesion: Session, nino_id: int) -> list[int]:
    """Otorga una insignia por cada misión completa nueva y devuelve sus id."""
    existentes = set(insignias(sesion, nino_id))
    misiones = sesion.exec(select(Mision).order_by(Mision.id)).all()
    nuevas: list[int] = []

    for mision in misiones:
        if mision.id in existentes:
            continue
        completadas, total = progreso_mision(sesion, nino_id, mision.id)
        if total > 0 and completadas >= total:
            sesion.add(InsigniaGanada(nino_id=nino_id, mision_id=mision.id))
            nuevas.append(mision.id)

    if nuevas:
        sesion.commit()
    return nuevas


def al_registrar_intento(sesion: Session, nino_id: int) -> None:
    """Enganche ejecutado tras guardar un intento."""
    otorgar_insignias(sesion, nino_id)


def progreso(sesion: Session, nino_id: int) -> dict:
    """Devuelve el estado de todas las misiones para el niño."""
    ganadas = set(insignias(sesion, nino_id))
    misiones = sesion.exec(select(Mision).order_by(Mision.id)).all()
    resultado = []
    for mision in misiones:
        completadas, total = progreso_mision(sesion, nino_id, mision.id)
        resultado.append(
            {
                "id": mision.id,
                "nombre": mision.nombre,
                "completadas": completadas,
                "total": total,
                "insignia": mision.id in ganadas,
            }
        )
    return {"misiones": resultado}
