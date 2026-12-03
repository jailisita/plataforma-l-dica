"""Esquemas de Pydantic para validar entradas y salidas de la API."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

AvatarValido = Literal["colibri", "tortuga", "delfin", "jaguar", "buho", "rana"]


class PreguntaEntrada(BaseModel):
    """Datos requeridos para crear o reemplazar una pregunta."""

    enunciado: str = Field(min_length=1)
    opciones: list[str] = Field(min_length=3, max_length=4)
    respuesta_correcta: str

    @field_validator("enunciado", "respuesta_correcta")
    @classmethod
    def no_vacio(cls, valor: str) -> str:
        limpio = valor.strip()
        if not limpio:
            raise ValueError("El campo no puede estar vacío")
        return limpio

    @model_validator(mode="after")
    def validar_respuesta_en_opciones(self) -> "PreguntaEntrada":
        if self.respuesta_correcta not in self.opciones:
            raise ValueError("La respuesta correcta debe estar entre las opciones")
        return self


class PreguntaSalida(BaseModel):
    """Representación pública de una pregunta."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    enunciado: str
    opciones: list[str]
    respuesta_correcta: str


class ActividadEntrada(BaseModel):
    """Datos requeridos para crear o actualizar una actividad con sus preguntas."""

    titulo: str
    descripcion: str = ""
    orden: int = Field(default=1, ge=1)
    preguntas: list[PreguntaEntrada] = Field(min_length=5)

    @field_validator("titulo")
    @classmethod
    def validar_titulo(cls, valor: str) -> str:
        limpio = valor.strip()
        if not limpio:
            raise ValueError("El título no puede estar vacío")
        return limpio


class ActividadSalida(BaseModel):
    """Representación pública de una actividad y sus preguntas."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    titulo: str
    descripcion: str
    orden: int
    preguntas: list[PreguntaSalida]


class NinoSalida(BaseModel):
    """Representación pública de un niño."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    alias: str
    avatar: str


class IngresoNinoEntrada(BaseModel):
    """Datos para el ingreso de un niño a su clase."""

    codigo: str
    nino_id: int
    avatar: AvatarValido
