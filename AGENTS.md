# AGENTS.md

Contexto del proyecto para los agentes de IA. Léalo antes de cualquier cambio.

## Proyecto

Plataforma web lúdica de cursos para niños. Curso: Lectura. Mecánica: Estrellas.
Roles: docente y niño. El niño entra con código de clase y avatar, sin correo.

## Stack

- Python 3.11+, FastAPI, Jinja2
- SQLModel con SQLite en desarrollo y PostgreSQL al publicar
- pytest con TestClient, Ruff
- GitHub Actions para CI y Render para despliegue

## Comandos

- Instalar: `pip install -r requirements-dev.txt`
- Ejecutar: `uvicorn app.main:app --reload`
- Pruebas: `pytest -v` (o `pytest -q` para salida breve)
- Estilo: `ruff check .`
- Pre-commit: `pre-commit install` (ejecuta ruff y pytest en cada commit)
- Entrega semanal: `python entregar.py N` (genera PDF en `entregas/semana-N.pdf`)

## Estructura clave

- `app/main.py`: punto de entrada, monta `/static` y registra routers
- `app/proyecto.py`: datos del proyecto (APRENDIZ, CURSO, MECANICA, URL_PUBLICA, VERSION) — cámbielo aquí
- `app/rutas/`: reciben petición y llaman a servicios; sin regla de negocio
  - `paginas.py`: páginas HTML (`/`, `/sw.js`)
  - `api.py`: endpoints REST (`/salud`, `/api/proyecto`)
- `app/servicios/`: regla de negocio, con pruebas propias
- `app/modelos/`: tablas SQLModel (se definen en semana 3)
- `app/templates/` y `app/static/`: interfaz y PWA (manifest.json, sw.js, iconos)
- `tests/`: pruebas unitarias; `tests/aceptacion/`: criterios de `specs/spec.md`
- `specs/`: especificación, flujo de usuario, plan técnico, tareas y ADRs
- `prompts/`: prompts versionados (`semana-N-tema.md`)
- `entregas/`: respuestas semanales; `entregar.py` genera el PDF

## Entorno y secretos

- Copie `.env.example` a `.env` y complete `SECRET_KEY` y `DATABASE_URL`
- `.env` está en `.gitignore` — nunca lo suba
- En desarrollo: `DATABASE_URL=sqlite:///./plataforma.db`
- En Render: `DATABASE_URL` apunta a PostgreSQL; `SECRET_KEY` se genera automáticamente

## Convenciones

- Nombres en español, claros y completos
- Cambios pequeños, una tarea por rama, prueba antes del código
- Rutas en `app/rutas/` no contienen lógica de negocio
- Servicios en `app/servicios/` son probables de forma independiente
- Pruebas de aceptación en `tests/aceptacion/test_<historia>.py`
- Al iniciar cada sesión, leer STATE.md.

## Qué no hacer

- No escribir claves ni contraseñas en el código: se leen de variables de entorno
- No instalar dependencias sin verificar que existen en pypi.org
- No modificar ni borrar pruebas para que pasen
- No usar datos personales reales
- No editar `app/proyecto.py` en producción sin actualizar `URL_PUBLICA`
- No hacer commit ni push: los hace el desarrollador


## CI / Despliegue

- CI (`.github/workflows/ci.yml`): ruff → pytest → smoke test en `/salud`
- Render (`render.yaml`): `buildCommand: pip install -r requirements.txt`, `startCommand: uvicorn app.main:app --host 0.0.0.0 --port $PORT`, health check en `/salud`
- Auto-deploy al pasar checks en main

## Lecciones aprendidas

Cada vez que el agente se equivoque, escriba aquí la regla que evita repetir el error.

- Las dependencias de FastAPI se declaran con `Annotated[Session, Depends(obtener_sesion)]`, porque Ruff rechaza `Depends` como valor por defecto (B008).
- En SQLModel, las listas como `opciones` en `Pregunta` deben declararse con `Field(sa_column=Column(JSON))`, y los modelos deben importarse antes de llamar a `SQLModel.metadata.create_all(motor)`.
- En `app/db.py`, el argumento `connect_args={"check_same_thread": False}` solo se aplica cuando `DATABASE_URL` comienza por `sqlite`, para mantener compatibilidad con PostgreSQL en Render.
- En pruebas y carga inicial de Lectura, cada pregunta de comprensión debe tener una única respuesta objetiva sustentada en el cuento, evitando preguntas abiertas ambiguas en opciones múltiples.
- Los campos `datetime` se declaran con `sa_column=Column(DateTime)` y se guardan en hora de Colombia (`timezone(timedelta(hours=-5))`), porque SQLModel rechaza fechas sin zona horaria en otras columnas.
- Los campos de formulario en rutas FastAPI se reciben con `Annotated[..., Form()]` para cumplir con la regla B008 de Ruff.