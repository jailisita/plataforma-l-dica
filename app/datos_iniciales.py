"""Carga inicial idempotente del curso de Matemáticas."""

import os

from sqlmodel import Session, select

from app.modelos import Actividad, Clase, Docente, Mision, Nino, Pregunta
from app.servicios.docentes import crear_docente

ACTIVIDADES_INICIALES = [
    {
        "titulo": "Sumas y restas divertidas",
        "descripcion": "Resuelve operaciones básicas de suma y resta en situaciones cotidianas.",
        "orden": 1,
        "preguntas": [
            {
                "enunciado": (
                    "Si tienes 8 manzanas y te regalan 5 más, ¿cuántas manzanas tienes en total?"
                ),
                "opciones": ["12", "13", "14"],
                "respuesta_correcta": "13",
            },
            {
                "enunciado": "En una caja había 15 lápices y se usaron 6. ¿Cuántos lápices quedan?",
                "opciones": ["8", "9", "10", "11"],
                "respuesta_correcta": "9",
            },
            {
                "enunciado": "¿Cuánto es 24 + 13?",
                "opciones": ["36", "37", "38"],
                "respuesta_correcta": "37",
            },
            {
                "enunciado": (
                    "Camila tenía 20 calcomanías y regaló 7 a su amigo. ¿Cuántas le quedaron?"
                ),
                "opciones": ["12", "13", "14"],
                "respuesta_correcta": "13",
            },
            {
                "enunciado": "¿Cuál es el resultado de 40 - 15?",
                "opciones": ["20", "25", "30", "35"],
                "respuesta_correcta": "25",
            },
        ],
    },
    {
        "titulo": "Multiplicación en acción",
        "descripcion": "Practica las tablas de multiplicar y el conteo en grupos iguales.",
        "orden": 2,
        "preguntas": [
            {
                "enunciado": "¿Cuánto es 3 × 4?",
                "opciones": ["7", "12", "15"],
                "respuesta_correcta": "12",
            },
            {
                "enunciado": (
                    "Si hay 5 bolsas con 2 naranjas cada una, ¿cuántas naranjas hay en total?"
                ),
                "opciones": ["7", "10", "12"],
                "respuesta_correcta": "10",
            },
            {
                "enunciado": "¿Cuánto es 6 × 5?",
                "opciones": ["25", "30", "35", "40"],
                "respuesta_correcta": "30",
            },
            {
                "enunciado": (
                    "Un pulpo tiene 8 tentáculos. ¿Cuántos tentáculos tienen 2 pulpos juntos?"
                ),
                "opciones": ["14", "16", "18"],
                "respuesta_correcta": "16",
            },
            {
                "enunciado": "¿Cuánto es 4 × 7?",
                "opciones": ["24", "28", "32"],
                "respuesta_correcta": "28",
            },
        ],
    },
    {
        "titulo": "Figuras y medidas",
        "descripcion": "Reconoce figuras geométricas, medidas simples y partes de un todo.",
        "orden": 3,
        "preguntas": [
            {
                "enunciado": "¿Cuántos lados tiene un triángulo?",
                "opciones": ["3", "4", "5"],
                "respuesta_correcta": "3",
            },
            {
                "enunciado": "¿Qué figura tiene 4 lados iguales y 4 esquinas iguales?",
                "opciones": ["Círculo", "Triángulo", "Cuadrado", "Óvalo"],
                "respuesta_correcta": "Cuadrado",
            },
            {
                "enunciado": "¿Cuántos minutos tiene una hora?",
                "opciones": ["30", "60", "100"],
                "respuesta_correcta": "60",
            },
            {
                "enunciado": (
                    "Si partes una pizza en 2 partes iguales y te comes 1, ¿qué fracción comiste?"
                ),
                "opciones": ["1/2", "1/3", "1/4"],
                "respuesta_correcta": "1/2",
            },
            {
                "enunciado": "¿Cuántos centímetros tiene 1 metro?",
                "opciones": ["10", "50", "100"],
                "respuesta_correcta": "100",
            },
        ],
    },
]


def cargar_datos_iniciales(sesion: Session) -> None:
    """Inserta una clase, tres niños y tres actividades si la base de datos está vacía."""
    if sesion.exec(select(Clase)).first() is not None:
        return

    clase = Clase(nombre="Matemáticas 3.º A", codigo="MAT301")
    sesion.add(clase)
    sesion.flush()

    ninos = [
        Nino(alias="Colibrí Veloz", avatar="colibri", clase_id=clase.id),
        Nino(alias="Tortuga Sabia", avatar="tortuga", clase_id=clase.id),
        Nino(alias="Delfín Alegre", avatar="delfin", clase_id=clase.id),
    ]
    sesion.add_all(ninos)

    mision = Mision(
        nombre="Aventura Matemática",
        historia=(
            "Supera los tres desafíos de números y figuras para ganar la insignia del explorador."
        ),
    )
    sesion.add(mision)
    sesion.flush()

    for datos_act in ACTIVIDADES_INICIALES:
        actividad = Actividad(
            titulo=datos_act["titulo"],
            descripcion=datos_act["descripcion"],
            orden=datos_act["orden"],
            mision_id=mision.id,
        )
        sesion.add(actividad)
        sesion.flush()

        for datos_preg in datos_act["preguntas"]:
            sesion.add(
                Pregunta(
                    enunciado=datos_preg["enunciado"],
                    opciones=datos_preg["opciones"],
                    respuesta_correcta=datos_preg["respuesta_correcta"],
                    actividad_id=actividad.id,
                )
            )

    sesion.commit()


def cargar_docente_inicial(sesion: Session) -> None:
    """Crea el usuario docente inicial si DOCENTE_CONTRASENA está definida y no hay docentes."""
    contrasena = os.getenv("DOCENTE_CONTRASENA")
    if not contrasena:
        return
    if sesion.exec(select(Docente)).first() is not None:
        return
    crear_docente(sesion, "docente", contrasena)
