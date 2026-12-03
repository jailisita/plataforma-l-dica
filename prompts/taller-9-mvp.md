# Taller 9: producto mínimo viable

Curso: Matemáticas. Mecánica: Misiones e insignias.

## Entrada del niño

**Objetivo:** implementar la entrada del niño con código de clase, alias, avatar y sesión con cookie firmada.

**Herramienta y modelo:** Antigravity (Gemini 4 Hydrogen Medium).

**Prompt:**

```text
Lee AGENTS.md, specs/spec.md, specs/respuestas-cliente.md, app/main.py, app/modelos/__init__.py, app/rutas/paginas.py, app/templates/base.html, app/static/estilos.css, tests/aceptacion/conftest.py y tests/aceptacion/test_ingreso_nino.py.
Implementa la entrada del niño: SessionMiddleware en app/main.py, dependencias SesionDep y nino_actual en app/rutas/dependencias.py, lógica en app/servicios/ninos.py, endpoints en app/rutas/ninos.py (tags=["Niños"]) y páginas /entrar y /entrar/{codigo} en app/rutas/paginas.py con sus plantillas.
```

**Resultado:** Se implementó en el primer intento; pasaron todas las pruebas (31 passed) y `ruff check .` reportó `All checks passed!`.

## Pantalla de juego

**Objetivo:** implementar la pantalla de juego, evaluación de respuestas en el servidor y registro de intentos en hora de Colombia.

**Herramienta y modelo:** Antigravity (Gemini 4 Hydrogen Medium).

**Prompt:**

```text
Lee AGENTS.md, specs/spec.md, app/modelos/__init__.py, app/rutas/dependencias.py, app/rutas/paginas.py, app/servicios/actividades.py, tests/aceptacion/conftest.py y tests/aceptacion/test_juego.py.
Implementa app/servicios/fechas.py (ahora_colombia), actualiza Intento.fecha con sa_column=Column(DateTime), agrega app/servicios/juego.py, app/rutas/juego.py (tags=["Juego"]), plantillas juego.html y jugar.html, y app/static/juego.js sin exponer respuesta_correcta antes de responder.
```

**Resultado:** Se implementó en el primer intento; las 46 pruebas (incluidas las 15 de `test_juego.py`) y `ruff check .` pasaron en verde.

## Regla de la mecánica

**Objetivo:** implementar la mecánica Misiones e insignias en `app/servicios/mecanica.py` según `specs/contrato-mecanica.md`.

**Herramienta y modelo:** Antigravity (Gemini 4 Hydrogen Medium).

**Prompt:**

```text
Lee AGENTS.md, specs/respuestas-cliente.md, specs/contrato-mecanica.md, app/modelos/__init__.py, app/datos_iniciales.py, app/servicios/juego.py, app/rutas/juego.py, app/rutas/paginas.py, app/templates/juego.html, app/static/juego.js y tests/aceptacion/test_mecanica_misiones.py.
Agrega los modelos Mision, InsigniaGanada y Actividad.mision_id, implementa app/servicios/mecanica.py (UMBRAL = 60, progreso_mision, otorgar_insignias, insignias, al_registrar_intento, progreso), expón GET /api/progreso, conecta al_registrar_intento en POST /api/intentos y actualiza la carga inicial y /juego.
```

**Resultado:** Se implementó la mecánica Misiones e insignias; las 53 pruebas (incluidas las 7 de `test_mecanica_misiones.py`) y `ruff check .` pasaron en verde.

## Acceso del docente

**Objetivo:** implementar la autenticación del docente con hash PBKDF2-SHA256 y proteger POST/PUT/DELETE de `/api/actividades`.

**Herramienta y modelo:** Antigravity (Gemini 4 Hydrogen Medium).

**Prompt:**

```text
Lee AGENTS.md, specs/spec.md, app/modelos/__init__.py, app/rutas/dependencias.py, app/rutas/actividades.py, app/rutas/paginas.py, app/datos_iniciales.py, app/main.py, .env.example, tests/aceptacion/conftest.py, tests/aceptacion/test_docente.py y tests/aceptacion/test_actividades.py.
Agrega Docente en app/modelos/__init__.py, PBKDF2-SHA256 (600 000 iteraciones, sal de 16 bytes, hmac.compare_digest) en app/servicios/seguridad.py, crear_docente y autenticar en app/servicios/docentes.py, docente_actual en app/rutas/dependencias.py, rutas en app/rutas/docente.py, protección en app/rutas/actividades.py, carga del docente inicial desde DOCENTE_CONTRASENA y /docente/ingreso.
```

**Resultado:** Se implementó en el primer intento; las 65 pruebas (incluidas las 12 de `test_docente.py` y las 12 actualizadas de `test_actividades.py`) y `ruff check .` pasaron en verde.

## Reporte de progreso

**Objetivo:** implementar el reporte de progreso del docente en `/api/reporte` y `/docente/reporte`.

**Herramienta y modelo:** Antigravity (Gemini 4 Hydrogen Medium).

**Prompt:**

```text
Lee AGENTS.md, specs/spec.md, app/modelos/__init__.py, app/rutas/dependencias.py, app/rutas/docente.py, app/rutas/paginas.py y tests/aceptacion/test_reporte.py.
Crea app/servicios/reporte.py con generar_reporte(sesion, alias) ordenada por alias (intentos, actividades_completadas sin repetir, tiempo_juego_segundos), agrega GET /api/reporte en app/rutas/docente.py protegido con docente_actual, y crea /docente/reporte y /docente/salir con app/templates/reporte.html.
```

**Resultado:** Se implementó en el primer intento; las 70 pruebas (incluidas las 5 de `test_reporte.py`) y `ruff check .` pasaron en verde.

## Versión 1.0

**Objetivo:** documentar el producto en `README.md`, actualizar la versión a `1.0.0`, `STATE.md` y `AGENTS.md`.

**Herramienta y modelo:** Antigravity (Gemini 4 Hydrogen Medium).

**Prompt:**

```text
Lee AGENTS.md, STATE.md, specs/spec.md, specs/respuestas-cliente.md, specs/contrato-mecanica.md, app/proyecto.py, requirements.txt, .env.example, render.yaml y .github/workflows.
Reescribe README.md para la versión 1.0.0 con las ocho secciones en orden (Descripción, Funcionalidades, Requisitos, Ejecución local, Pruebas, Despliegue, Dirección pública y Limitaciones conocidas), sin contraseñas ni claves reales.
```

**Resultado:** Se actualizó `README.md`, `app/proyecto.py` (`VERSION = "1.0.0"`), `STATE.md` y `AGENTS.md`; las 70 pruebas y `ruff check .` pasaron en verde.
