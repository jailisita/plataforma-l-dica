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
