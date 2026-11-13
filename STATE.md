# STATE.md

## Estado actual
Repositorio publicado en GitHub con el CI en verde.
Página de inicio, /salud, /docs y /api/version funcionando en https://plataforma-ludica-ujma.onrender.com/
Endpoint /api/version implementado y probado (devuelve `proyecto.VERSION`).
Pruebas en `tests/test_inicio.py`: test_api_devuelve_la_version.

## Decisiones
| Fecha | Decisión | Motivo |
| --- | --- | --- |
| 2026-11-13 | Usar la plantilla del curso con FastAPI | Es el stack definido para el proyecto |
| 2026-11-13 | Endpoint /api/version simple, sin autenticación | Solo expone versión pública; datos sensibles están en /api/proyecto |
| 2026-11-13 | Alias /health para /salud | Compatibilidad con health checks estándar de Render |

## Siguiente paso
Implementar registro e inicio de sesión del docente (historia 1.1 del spec).
