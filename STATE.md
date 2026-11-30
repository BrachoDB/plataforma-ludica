# STATE.md

## Estado actual
Rama de trabajo `taller-8/actividades` con la especificación del MVP, el modelo de datos, la API CRUD de actividades y la carga inicial de Lectura terminados.
- `specs/respuestas-cliente.md` y `specs/spec.md` redactados con las historias H1 a H6 y las reglas exactas de Lectura con Estrellas.
- `app/modelos/__init__.py` con las 5 entidades del contrato (`Clase`, `Nino`, `Actividad`, `Pregunta`, `Intento`), `app/db.py` y diagrama ER en `specs/plan.md`.
- API CRUD `/api/actividades` implementada en `app/esquemas.py`, `app/servicios/actividades.py` y `app/rutas/actividades.py`.
- Carga inicial idempotente de Lectura (1 clase, 3 niños ficticios, 3 cuentos con 15 preguntas) en `app/datos_iniciales.py`, ejecutada en el `lifespan` de `app/main.py`.
- Todas las pruebas en verde (`pytest -v`: 21 passed, incluidas las 14 de aceptación) y estilo limpio (`ruff check .`).

## Decisiones
| Fecha | Decisión | Motivo |
| --- | --- | --- |
| 2026-11-13 | Usar la plantilla del curso con FastAPI | Es el stack definido para el proyecto |
| 2026-11-13 | Endpoint /api/version simple, sin autenticación | Solo expone versión pública; datos sensibles están en /api/proyecto |
| 2026-11-13 | Alias /health para /salud | Compatibilidad con health checks estándar de Render |
| 2026-11-30 | Separar esquemas Pydantic en `app/esquemas.py` | Validar entrada (422) y serializar salida con `id` de preguntas sin mezclar reglas de API con tablas SQLModel |
| 2026-11-30 | Eliminar y reemplazar preguntas explícitamente en servicio | Garantizar consistencia en `PUT` y `DELETE` tanto en SQLite como en PostgreSQL |
| 2026-11-30 | Pasar `check_same_thread=False` solo si `DATABASE_URL` es SQLite | Evitar error de argumento desconocido al conectar con PostgreSQL en Render |
| 2026-11-30 | Declarar sesión con `Annotated[Session, Depends(obtener_sesion)]` | Cumplir la regla B008 de Ruff evitando `Depends` en valores por defecto |
| 2026-11-30 | Carga inicial idempotente en `lifespan` verificando `Clase` | Asegurar que Render inicie con contenido de Lectura aunque reinicie su disco efímero |

## Siguiente paso
Publicar el PR de `taller-8/actividades` en GitHub, fusionar a `main`, verificar en Render y continuar en el taller 9: entrada del niño, pantalla de juego y regla de la mecánica Estrellas.
