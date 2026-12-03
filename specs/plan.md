# Plan técnico

## Arquitectura

Capas: rutas, servicios, modelos y plantillas.

## Modelo de datos

```mermaid
erDiagram
    Clase ||--o{ Nino : tiene
    Actividad ||--o{ Pregunta : contiene
    Nino ||--o{ Intento : realiza
    Actividad ||--o{ Intento : recibe

    Clase {
        int id PK
        str nombre
        str codigo
    }
    Nino {
        int id PK
        str alias
        str avatar
        int clase_id FK
    }
    Actividad {
        int id PK
        str titulo
        str descripcion
        int orden
    }
    Pregunta {
        int id PK
        str enunciado
        str opciones
        str respuesta_correcta
        int actividad_id FK
    }
    Intento {
        int id PK
        int nino_id FK
        int actividad_id FK
        int aciertos
        int total
        int duracion_segundos
        datetime fecha
    }
```

## Contrato de API

| Método | Ruta | Descripción | Respuesta |
| --- | --- | --- | --- |
| GET | /salud | Estado del servicio | 200 |

## Decisiones

Cada decisión importante se registra como ADR en `specs/adr/`.
