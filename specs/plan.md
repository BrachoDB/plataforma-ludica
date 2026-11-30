# Plan técnico

## Arquitectura

Capas: rutas (`app/rutas/`), servicios (`app/servicios/`), modelos (`app/modelos/`), esquemas (`app/esquemas.py`) y plantillas (`app/templates/`).

## Modelo de datos

```mermaid
erDiagram
    CLASE ||--o{ NINO : tiene
    ACTIVIDAD ||--o{ PREGUNTA : contiene
    NINO ||--o{ INTENTO : realiza
    ACTIVIDAD ||--o{ INTENTO : recibe

    CLASE {
        int id PK
        str nombre
        str codigo
    }
    NINO {
        int id PK
        str alias
        str avatar
        int clase_id FK
    }
    ACTIVIDAD {
        int id PK
        str titulo
        str descripcion
        int orden
    }
    PREGUNTA {
        int id PK
        str enunciado
        json opciones
        str respuesta_correcta
        int actividad_id FK
    }
    INTENTO {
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
| GET | /health | Alias de estado del servicio | 200 |
| GET | /api/version | Versión de la aplicación | 200 |
| GET | /api/proyecto | Datos de identificación del proyecto | 200 |
| GET | /api/actividades | Lista actividades ordenadas por `orden` | 200 |
| POST | /api/actividades | Crea una actividad con sus preguntas | 201 / 422 |
| GET | /api/actividades/{id} | Consulta una actividad por su identificador | 200 / 404 |
| PUT | /api/actividades/{id} | Actualiza la actividad y reemplaza sus preguntas | 200 / 404 / 422 |
| DELETE | /api/actividades/{id} | Elimina la actividad y sus preguntas | 204 / 404 |

## Decisiones

Cada decisión importante se registra como ADR en `specs/adr/`.
