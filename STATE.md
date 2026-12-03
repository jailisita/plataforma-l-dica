# STATE.md

Estado del proyecto. Léalo al iniciar cada sesión de trabajo y actualícelo al cerrarla.

## Estado actual

- Especificación del MVP (`specs/spec.md` y `specs/respuestas-cliente.md`) completada para el curso **Matemáticas** con la mecánica **Misiones e insignias**.
- Modelo de datos en `app/modelos/__init__.py` (`Clase`, `Nino`, `Actividad`, `Pregunta`, `Intento`), conexión en `app/db.py` y diagrama ER en `specs/plan.md`.
- API REST CRUD de `/api/actividades` implementada en `app/esquemas.py`, `app/servicios/actividades.py` y `app/rutas/actividades.py`.
- Carga inicial idempotente en `app/datos_iniciales.py` con 1 clase (`MAT301`), 3 niños y 3 actividades de Matemáticas (15 preguntas verificadas).
- Todas las pruebas (`pytest -v`: 21 passed) y `ruff check .` en verde.

## Decisiones

| Fecha | Decisión | Motivo |
| --- | --- | --- |
| AAAA-MM-DD | Usar la plantilla del curso con FastAPI | Es el stack definido para el proyecto |
| 2026-11-10 | Reutilizar `proyecto.VERSION` en `GET /api/version` y cubrirlo con una prueba | Mantener una fuente única para la versión y verificar el endpoint |
| 2026-12-02 | Separar validación en `app/esquemas.py` y lógica en `app/servicios/actividades.py` | Respetar la arquitectura por capas y devolver HTTP 422 automáticamente |
| 2026-12-02 | Ejecutar `cargar_datos_iniciales` en `lifespan` solo si `Clase` está vacía | Garantizar contenido inicial en Render tras reinicios sin duplicar registros |

## Siguiente paso

Taller 9: implementar la entrada del niño con código de clase, alias y avatar, la pantalla de juego de actividades y la regla de la mecánica Misiones e insignias.
