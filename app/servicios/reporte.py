"""Lógica de negocio para el reporte de progreso del docente."""

from sqlmodel import Session, select

from app.modelos import Intento, Nino


def generar_reporte(sesion: Session, alias: str | None = None) -> list[dict]:
    """Calcula intentos, actividades completadas y tiempo de juego por niño."""
    ninos = sesion.exec(select(Nino).order_by(Nino.alias)).all()
    filtro = alias.strip().lower() if alias else ""
    if filtro:
        ninos = [n for n in ninos if filtro in n.alias.lower()]

    filas: list[dict] = []
    for nino in ninos:
        intentos = sesion.exec(select(Intento).where(Intento.nino_id == nino.id)).all()
        filas.append(
            {
                "nino_id": nino.id,
                "alias": nino.alias,
                "avatar": nino.avatar,
                "intentos": len(intentos),
                "actividades_completadas": len({i.actividad_id for i in intentos}),
                "tiempo_juego_segundos": sum(i.duracion_segundos for i in intentos),
            }
        )
    return filas
