# Especificación

## Contexto

Plataforma web lúdica de **Matemáticas** para niños de 6 a 10 años con la mecánica **Misiones e insignias**. Permite que un docente gestione actividades de selección múltiple (con 3 o 4 opciones y una respuesta correcta) y consulte el progreso de su clase, mientras los niños resuelven misiones educativas ingresando con un código de clase de 6 caracteres, su alias y un avatar, sin correo ni contraseña.

## Historias de usuario

### H1. El docente gestiona las actividades del curso

Como docente, quiero crear, listar, consultar, actualizar y eliminar actividades con sus preguntas de Matemáticas, para mantener organizado el contenido del curso.

**Criterios de aceptación**

- Dado que no hay actividades registradas, cuando se consulta `GET /api/actividades`, entonces la respuesta tiene código 200 y devuelve una lista vacía `[]`.
- Dado que se envía `POST /api/actividades` con título, orden y al menos 5 preguntas (cada una con 3 a 4 opciones y una respuesta correcta incluida en las opciones), cuando se procesa la petición, entonces la respuesta tiene código 201 y devuelve la actividad con su `id` y el `id` de cada pregunta.
- Dado que se envía `POST /api/actividades` con título vacío, menos de 5 preguntas, una pregunta con menos de 3 o más de 4 opciones, o una respuesta correcta fuera de las opciones, cuando se valida la petición, entonces la respuesta tiene código 422.
- Dado que existe una actividad con sus preguntas, cuando se actualiza con `PUT /api/actividades/{id}` o se elimina con `DELETE /api/actividades/{id}`, entonces se reemplazan sus preguntas (código 200) o se eliminan la actividad y sus preguntas (código 204), y si el `id` no existe responde 404.

### H2. La plataforma inicia con contenido del curso

Como docente y administrador, quiero que la plataforma cargue una clase de ejemplo, 3 niños ficticios y 3 actividades de Matemáticas al iniciar si la base de datos está vacía, para que la aplicación tenga contenido desde el primer despliegue.

**Criterios de aceptación**

- Dado que la base de datos está vacía, cuando inicia la aplicación, entonces se crea 1 clase con código de 6 caracteres, 3 niños con alias y avatares válidos (`colibri`, `tortuga`, `delfin`, `jaguar`, `buho`, `rana`) y 3 actividades de Matemáticas con al menos 5 preguntas cada una.
- Dado que la base de datos ya contiene datos iniciales, cuando se vuelve a ejecutar la carga inicial o se reinicia la aplicación, entonces no se duplican las clases, los niños ni las actividades.

### H3. El niño entra con el código de la clase, su alias y un avatar

Como niño, quiero ingresar escribiendo el código de mi clase, eligiendo mi alias de la lista y seleccionando uno de los 6 avatares, para jugar sin necesidad de correo ni contraseña.

**Criterios de aceptación**

- Dado que el niño escribe un código de clase válido de 6 caracteres, cuando consulta su clase, entonces visualiza únicamente los alias de los niños pertenecientes a esa clase y los 6 avatares disponibles.
- Dado que el niño selecciona su alias y un avatar válido (`colibri`, `tortuga`, `delfin`, `jaguar`, `buho` o `rana`), cuando confirma su entrada, entonces inicia sesión en la plataforma con ese avatar asignado.

### H4. El niño resuelve una actividad y sabe de inmediato si acertó

Como niño, quiero responder cada pregunta de una actividad y recibir retroalimentación inmediata, para aprender de mis aciertos y errores mientras avanzo.

**Criterios de aceptación**

- Dado que el niño responde una pregunta de una actividad, cuando envía su opción elegida, entonces la plataforma le indica de inmediato si la respuesta es correcta o incorrecta.
- Dado que el niño responde la última pregunta de una actividad, cuando finaliza la actividad completa, entonces se registra un intento con `aciertos`, `total`, `duracion_segundos` y `fecha`, y se calcula el porcentaje como `(aciertos / total) * 100`.

### H5. La plataforma aplica la regla de la mecánica Misiones e insignias

Como niño, quiero completar actividades dentro de una misión para ganar su insignia, para sentir motivación al avanzar en Matemáticas.

**Criterios de aceptación**

- Dado que una misión agrupa 3 o más actividades con nombre e historia corta, cuando el niño obtiene 60 % o más de aciertos en un intento de una actividad, entonces esa actividad cuenta como completada en la misión.
- Dado que una misión tiene 3 actividades y el niño completa 2 de ellas con 60 % o más, cuando consulta el estado de la misión, entonces el progreso reportado es `2 / 3`.
- Dado que el niño completa todas las actividades de la misión con 60 % o más, cuando finaliza la última actividad pendiente, entonces gana la insignia de la misión una sola vez y no la pierde aunque repita una actividad con un porcentaje menor al 60 %.

### H6. El docente consulta el progreso de cada niño

Como docente, quiero ver las actividades completadas, el progreso en las misiones, las insignias obtenidas y el tiempo de juego de cada niño, para hacer seguimiento al aprendizaje de la clase.

**Criterios de aceptación**

- Dado que un niño ha realizado múltiples intentos en la misma actividad con 60 % o más, cuando el docente consulta el progreso del niño, entonces esa actividad se cuenta una sola vez entre las actividades completadas.
- Dado que un niño ha registrado varios intentos, cuando el docente consulta su tiempo de juego, entonces el sistema muestra la suma de `duracion_segundos` de todos los intentos del niño.

## Requisitos funcionales

| Código | Requisito | Historia |
| --- | --- | --- |
| RF1 | CRUD completo de actividades y preguntas vía `/api/actividades` ordenado por `orden`. | H1 |
| RF2 | Carga inicial idempotente de 1 clase, 3 niños y 3 actividades de 5 preguntas de Matemáticas. | H2 |
| RF3 | Acceso de niños por código de clase de 6 caracteres, alias y selección entre 6 avatares. | H3 |
| RF4 | Resolución de actividades pregunta a pregunta con registro de `Intento`. | H4 |
| RF5 | Cálculo de avance por misión (umbral 60 %) y otorgamiento único de insignias. | H5 |
| RF6 | Panel de métricas del docente con actividades completadas sin repetir y tiempo total de juego. | H6 |

## Requisitos no funcionales

| Código | Requisito | Cómo se verifica |
| --- | --- | --- |
| RNF1 | Persistencia relacional con SQLModel (SQLite en desarrollo, PostgreSQL en producción) vía `DATABASE_URL`. | Pruebas con SQLite en memoria y arranque en Render. |
| RNF2 | Validación automática de contratos de entrada con Pydantic (HTTP 422 ante datos inválidos). | Pruebas de aceptación en `tests/aceptacion/test_actividades.py`. |
| RNF3 | Calidad de código y estilo sin errores ni advertencias. | Ejecución de `ruff check .` y `pytest -v` en CI. |

## Casos límite

- Peticiones `GET`, `PUT` o `DELETE` a `/api/actividades/{id}` con un identificador inexistente deben responder `404`.
- Reiniciar la aplicación cuando ya existen registros en la base de datos no debe duplicar la clase ni las actividades iniciales.
- Repetir una actividad ya completada con menos del 60 % no debe revocar la insignia ya obtenida ni restar progreso.

## Fuera de alcance

- Tipos de actividad distintos a preguntas de selección múltiple de 3 a 4 opciones (por ejemplo, arrastrar elementos, completar texto libre o tocar elementos en un mapa).
- Autenticación del docente con correo electrónico, contraseña o recuperación de cuenta.
- Edición de misiones e insignias desde la interfaz en el MVP del taller 8 (se implementa en el taller 9).

## Criterios de terminado

- Especificación aprobada y registrada en `specs/spec.md` junto con `specs/respuestas-cliente.md`.
- Modelo de datos, API CRUD de actividades y carga inicial implementados pasando todas las pruebas de `tests/aceptacion/`.
- `ruff check .` y `pytest -v` en verde, PR fusionado en `main`, CI en verde y `/api/actividades` respondiendo en Render.

## Dudas abiertas

| Duda | Supuesto |
| --- | --- |
| ¿Cuál es la duración mínima o máxima esperada por intento? | Se registra la duración real en segundos (`duracion_segundos >= 0`) sin límite máximo fijo en el MVP. |
| ¿Un docente puede crear nuevas clases o niños en el MVP? | En el MVP se trabaja con la clase y los niños generados en la carga inicial. |
