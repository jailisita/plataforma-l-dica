# Taller 8: especificación, modelo de datos y actividades

Curso: Matemáticas. Mecánica: Misiones e insignias.

## Especificación

**Objetivo:** redactar `specs/spec.md` con las seis historias del MVP.

**Herramienta y modelo:** Antigravity (Gemini 4 Hydrogen Medium).

**Prompt:**

```text
Lee AGENTS.md, specs/encargo.md, specs/ficha-mecanica.md, specs/dudas-encargo.md y specs/respuestas-cliente.md.
Redacta en specs/spec.md la especificación del MVP de la plataforma (curso Matemáticas, mecánica Misiones e insignias) con exactamente las seis historias de usuario H1-H6, al menos dos criterios Dado/Cuando/Entonces por historia usando los valores exactos de specs/respuestas-cliente.md, requisitos funcionales y no funcionales, casos límite, fuera de alcance, criterios de terminado y dudas abiertas con columna Supuesto.
```

**Resultado:** Se redactó `specs/spec.md` con las 6 historias de usuario (H1–H6), criterios medibles Dado/Cuando/Entonces alineados a la mecánica Misiones e insignias (umbral de 60 %, progreso por misión e insignia única) y tabla de dudas abiertas con supuestos.

## Modelo de datos

**Objetivo:** crear los modelos, `app/db.py`, el `lifespan` en `app/main.py` y el diagrama entidad-relación en `specs/plan.md`.

**Herramienta y modelo:** Antigravity (Gemini 4 Hydrogen Medium).

**Prompt:**

```text
Lee AGENTS.md, specs/spec.md, specs/plan.md y app/main.py.
Crea en app/modelos/__init__.py los modelos SQLModel Clase, Nino, Actividad, Pregunta (opciones en columna JSON) e Intento según el contrato de datos.
Crea app/db.py con URL_BASE_DATOS desde DATABASE_URL, motor, crear_tablas() y obtener_sesion().
Agrega el lifespan en app/main.py llamando a crear_tablas() y el diagrama erDiagram en specs/plan.md.
```

**Resultado:** Se implementaron las 5 entidades en `app/modelos/__init__.py`, la conexión y creación de tablas en `app/db.py`, el ciclo de vida en `app/main.py` y el diagrama Mermaid en `specs/plan.md`. `pytest -v` (7 passed) y `ruff check .` (All checks passed!) en verde.

## API de actividades

**Objetivo:** implementar el CRUD de actividades hasta que pasen las pruebas de aceptación.

**Herramienta y modelo:** Antigravity (Gemini 4 Hydrogen Medium).

**Prompt:**

```text
Lee AGENTS.md, la historia H1 de specs/spec.md, app/modelos/__init__.py, app/db.py, tests/aceptacion/conftest.py y tests/aceptacion/test_actividades.py.
Implementa la API CRUD de /api/actividades con esquemas Pydantic en app/esquemas.py, lógica en app/servicios/actividades.py, rutas en app/rutas/actividades.py (tags=["Actividades"], Annotated[Session, Depends(obtener_sesion)]) y registra el router en app/main.py sin modificar tests/.
```

**Resultado:** Se implementó en el primer intento; las 19 pruebas (7 existentes + 12 de `test_actividades.py`) pasaron y `ruff check .` reportó `All checks passed!`.

## Contenido inicial

**Objetivo:** cargar 3 actividades de 5 preguntas del curso de Matemáticas.

**Herramienta y modelo:** Antigravity (Gemini 4 Hydrogen Medium).

**Prompt:**

```text
Lee AGENTS.md, specs/encargo.md, specs/respuestas-cliente.md, app/modelos/__init__.py, app/main.py y tests/aceptacion/test_datos_iniciales.py.
Crea en app/datos_iniciales.py la función cargar_datos_iniciales(sesion) que cargue de forma idempotente 1 clase (código de 6 caracteres), 3 niños con alias de animales y avatares válidos, y 3 actividades de Matemáticas de 5 preguntas cada una para niños de 6 a 10 años, y llámala desde el lifespan de app/main.py.
```

**Resultado:** Se crearon las 3 actividades (15 preguntas revisadas de Matemáticas para 6–10 años) y se verificó idempotencia; todas las pruebas de `pytest -v` (21 passed) y `ruff check .` pasaron.
