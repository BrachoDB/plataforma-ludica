# STATE.md

## Estado actual
MVP completo, versión `1.0.0`. Todas las historias de usuario (H1 a H6) y sus pruebas de aceptación están implementadas, verificadas e integradas en `main`:
- Entrada del niño con código de clase, alias, 6 avatares y sesión firmada (`SessionMiddleware`).
- Pantalla de juego (`/juego`, `/juego/{id}`) con evaluación de respuestas en el servidor y registro de intentos en hora de Colombia (`UTC-5`).
- Mecánica **Estrellas** aislada en `app/servicios/mecanica.py` según `specs/contrato-mecanica.md`.
- Acceso del docente con contraseña en hash PBKDF2-SHA256 (`app/servicios/seguridad.py`), protección de `POST`, `PUT` y `DELETE` en `/api/actividades` y creación inicial desde `DOCENTE_CONTRASENA`.
- Reporte de progreso del docente (`/api/reporte` y `/docente/reporte`) con filtro por alias.
- Suite de pruebas en verde (`74 passed`) y `ruff check .` sin errores.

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
| 2026-12-03 | Evaluar respuestas en el servidor y omitir `respuesta_correcta` en `/jugar` | Evitar que el navegador conozca las respuestas correctas antes de responder |
| 2026-12-03 | Almacenar fechas de intentos en hora de Colombia con `sa_column=Column(DateTime)` | Evitar desfase UTC en Render y errores de SQLModel con fechas sin zona horaria |
| 2026-12-03 | Hash de contraseña docente con PBKDF2-SHA256 (600 000 iteraciones) y `hmac.compare_digest` | Proteger credenciales sin dependencias externas y leer la contraseña inicial desde `DOCENTE_CONTRASENA` |

## Siguiente paso
Realizar el recorrido de aceptación en Render, publicar la etiqueta `v1.0` y, opcionalmente, implementar las actividades extra (mecánica en el reporte del docente y exportación a CSV).
