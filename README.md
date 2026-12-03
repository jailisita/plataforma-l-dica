# Plataforma lúdica de Matemáticas

## Descripción

Plataforma web educativa para niños de 6 a 10 años enfocada en el curso de **Matemáticas** mediante la mecánica **Misiones e insignias**. Permite que los estudiantes resuelvan actividades de selección múltiple en un entorno lúdico y que el docente gestione el contenido y consulte el progreso de su clase.

## Funcionalidades

- **H1. Gestión de actividades:** el docente autenticado crea, consulta, actualiza y elimina actividades con preguntas de 3 a 4 opciones vía `/api/actividades`.
- **H2. Carga inicial:** al iniciar con la base de datos vacía, la aplicación crea de forma idempotente 1 clase (`MAT301`), 3 niños, 1 misión y 3 actividades de Matemáticas.
- **H3. Entrada del niño:** el niño ingresa con el código de su clase, selecciona su alias y elige uno de los 6 avatares con sesión firmada.
- **H4. Pantalla de juego:** el niño responde preguntas una a una, recibe retroalimentación inmediata evaluada en el servidor y registra su intento en hora de Colombia.
- **H5. Misiones e insignias:** una actividad cuenta como completada al obtener 60 % o más y la insignia se otorga una sola vez al completar todas las actividades de la misión.
- **H6. Reporte de progreso:** el docente consulta los intentos, las actividades completadas sin repetir y el tiempo de juego por niño con filtro por alias.

## Requisitos

- Python 3.11 o superior (probado con Python 3.13).
- Git y entorno virtual (`venv`).

## Ejecución local

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt
$env:SECRET_KEY = "[clave secreta de sesion]"
$env:DOCENTE_CONTRASENA = "[contrasena del docente]"
uvicorn app.main:app --reload
```

La aplicación queda disponible en `http://127.0.0.1:8000` y la documentación interactiva en `http://127.0.0.1:8000/docs`.

## Pruebas

```powershell
python -m pytest -v
ruff check .
```

## Despliegue

El proyecto se despliega automáticamente en Render desde la rama `main`. En la pestaña **Environment** del servicio se configura `DOCENTE_CONTRASENA` (junto con `SECRET_KEY` generada por `render.yaml`). Cada `push` y `pull_request` ejecuta el workflow de integración continua en GitHub Actions (`.github/workflows/ci.yml`), que verifica Ruff, `pytest` y el arranque de `uvicorn`.

## Dirección pública

[https://plataforma-ludica-1ljs.onrender.com](https://plataforma-ludica-1ljs.onrender.com)

## Limitaciones conocidas

- En el plan gratuito de Render la base de datos es SQLite sobre un disco temporal: el archivo `plataforma.db` se borra con cada despliegue y al reactivarse el servicio tras una suspensión por inactividad, por lo que los intentos previos se pierden y el contenido inicial junto con el usuario docente se crean de nuevo al iniciar.
- `GET /api/actividades` permanece público según el contrato de la historia H1 e incluye las respuestas correctas para la gestión del contenido; la pantalla de juego utiliza `/api/actividades/{id}/jugar`, que omite dichas respuestas.
- El número de aciertos de cada intento se envía desde el navegador al finalizar la actividad y el servidor valida que sea coherente con el total de preguntas.
