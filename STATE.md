# STATE.md

Estado del proyecto. Léalo al iniciar cada sesión de trabajo y actualícelo al cerrarla.

## Estado actual

- **MVP completo — Versión 1.0.0.**
- Implementados y verificados: entrada del niño con sesión (`taller-9/entrada`), pantalla de juego e intentos en hora de Colombia (`taller-9/juego`), regla de la mecánica Misiones e insignias (`taller-9/mecanica`), acceso del docente con PBKDF2-SHA256 y protección de actividades (`taller-9/docente`), reporte de progreso (`taller-9/reporte`) y documentación v1.0 (`taller-9/version-1`).
- Suite completa de 70 pruebas en verde (`pytest -v`) y `ruff check .` sin errores.

## Decisiones

| Fecha | Decisión | Motivo |
| --- | --- | --- |
| 2026-12-02 | Evaluar respuestas en el servidor y omitir `respuesta_correcta` en `/jugar` | Evitar exposición de respuestas en el navegador |
| 2026-12-02 | Usar PBKDF2-SHA256 (600 000 iteraciones, sal de 16 bytes) y `hmac.compare_digest` | Proteger credenciales del docente sin dependencias externas |
| 2026-12-02 | Aislar la mecánica Misiones e insignias en `app/servicios/mecanica.py` | Permitir pruebas unitarias directas y desacoplar el juego de la regla |
| 2026-12-02 | Guardar `Intento.fecha` en hora de Colombia con `sa_column=Column(DateTime)` | Evitar desfase UTC en Render y compatibilidad con SQLModel |

## Siguiente paso

Opcional: implementar actividades extra (columna de mecánica en `/docente/reporte` o exportación a CSV).
