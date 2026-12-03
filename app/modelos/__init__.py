"""Modelos de datos del MVP con SQLModel."""

from datetime import datetime

from sqlalchemy import JSON, Column, DateTime
from sqlmodel import Field, SQLModel

from app.servicios.fechas import ahora_colombia


class Clase(SQLModel, table=True):
    """Grupo escolar identificado por un código de 6 caracteres."""

    id: int | None = Field(default=None, primary_key=True)
    nombre: str
    codigo: str = Field(max_length=6, unique=True, index=True)


class Nino(SQLModel, table=True):
    """Estudiante perteneciente a una clase."""

    id: int | None = Field(default=None, primary_key=True)
    alias: str
    avatar: str
    clase_id: int = Field(foreign_key="clase.id")


class Mision(SQLModel, table=True):
    """Misión que agrupa actividades del curso para otorgar una insignia."""

    id: int | None = Field(default=None, primary_key=True)
    nombre: str
    historia: str = Field(default="")


class Actividad(SQLModel, table=True):
    """Actividad del curso compuesta por preguntas."""

    id: int | None = Field(default=None, primary_key=True)
    titulo: str
    descripcion: str = Field(default="")
    orden: int = Field(default=1)
    mision_id: int | None = Field(default=None, foreign_key="mision.id")


class InsigniaGanada(SQLModel, table=True):
    """Registro único de insignia ganada por un niño en una misión."""

    id: int | None = Field(default=None, primary_key=True)
    nino_id: int = Field(foreign_key="nino.id")
    mision_id: int = Field(foreign_key="mision.id")


class Docente(SQLModel, table=True):
    """Usuario docente con credenciales protegidas por hash."""

    id: int | None = Field(default=None, primary_key=True)
    usuario: str = Field(unique=True, index=True)
    hash_contrasena: str


class Pregunta(SQLModel, table=True):
    """Pregunta de selección múltiple asociada a una actividad."""

    id: int | None = Field(default=None, primary_key=True)
    enunciado: str
    opciones: list[str] = Field(sa_column=Column(JSON))
    respuesta_correcta: str
    actividad_id: int = Field(foreign_key="actividad.id")


class Intento(SQLModel, table=True):
    """Registro de resolución de una actividad por un niño."""

    id: int | None = Field(default=None, primary_key=True)
    nino_id: int = Field(foreign_key="nino.id")
    actividad_id: int = Field(foreign_key="actividad.id")
    aciertos: int
    total: int
    duracion_segundos: int
    fecha: datetime = Field(default_factory=ahora_colombia, sa_column=Column(DateTime))
