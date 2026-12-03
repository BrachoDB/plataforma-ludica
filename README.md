# Plataforma lúdica — Lectura (Estrellas)

## Descripción

Plataforma web lúdica diseñada para clubes de lectura escolares, enfocada en el curso **Lectura** con la mecánica **Estrellas**. Está dirigida a dos perfiles de usuario: **niños** (quienes ingresan con el código de su clase, eligen un alias y un avatar sin usar correo ni contraseña, leen cuentos cortos y responden preguntas de comprensión) y **docentes** (quienes administran las actividades del curso y consultan el reporte de progreso y tiempo de lectura).

## Funcionalidades

- **H1. Gestión de actividades por el docente:** Creación, consulta, actualización y eliminación de actividades de lectura con al menos 5 preguntas de 3 o 4 opciones, protegida mediante autenticación de docente.
- **H2. Carga inicial del curso:** Inicialización idempotente de una clase de ejemplo (`LEC301`), tres niños ficticios y tres cuentos de Lectura con sus preguntas al arrancar la aplicación.
- **H3. Entrada del niño:** Acceso mediante código de clase, selección de alias y elección de uno de los seis avatares disponibles (`colibri`, `tortuga`, `delfin`, `jaguar`, `buho`, `rana`) con sesión firmada.
- **H4. Pantalla de juego y retroalimentación:** Presentación secuencial de preguntas, validación de cada respuesta en el servidor con retroalimentación inmediata y registro del intento con duración y hora de Colombia.
- **H5. Regla de la mecánica Estrellas:** Asignación de 3 estrellas con 100 % de aciertos, 2 estrellas de 70 % a 99 % y 1 estrella con menos del 70 %, conservando siempre el mejor puntaje por actividad.
- **H6. Reporte de progreso del docente:** Consulta por niño de intentos realizados, actividades distintas completadas y tiempo total de juego en segundos/minutos, con filtro por alias.

## Requisitos

- Python 3.11 o superior.
- Git.
- Entorno virtual de Python (`venv`).

## Ejecución local

1. Crear y activar el entorno virtual en PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Instalar las dependencias del proyecto y de desarrollo:

```powershell
pip install -r requirements-dev.txt
```

3. Definir las variables de entorno en PowerShell (sin escribir claves reales en el repositorio):

```powershell
$env:SECRET_KEY = "[clave secreta para firmar sesiones]"
$env:DOCENTE_CONTRASENA = "[contraseña del docente]"
```

4. Iniciar el servidor de desarrollo:

```powershell
uvicorn app.main:app --reload
```

La aplicación quedará disponible en `http://127.0.0.1:8000`.

## Pruebas

Para ejecutar la suite completa de pruebas de aceptación y unitarias:

```powershell
python -m pytest -v
```

Para verificar el estilo y las reglas de análisis estático con Ruff:

```powershell
ruff check .
```

## Despliegue

El proyecto está configurado para desplegarse automáticamente en **Render** mediante el archivo `render.yaml` cuando los checks de integración continua en `main` finalizan con éxito:

- **Integración continua (`.github/workflows/ci.yml`):** Ejecuta `ruff check .`, `pytest` y una comprobación de humo sobre `/salud` en cada push y pull request.
- **Variables de entorno en Render:** `SECRET_KEY` se genera automáticamente mediante `render.yaml`, mientras que `DOCENTE_CONTRASENA` se configura manualmente en la pestaña *Environment* del servicio para crear la cuenta inicial del docente al arrancar.

## Dirección pública

https://plataforma-ludica-ujma.onrender.com/

## Limitaciones conocidas

- En Render, la base de datos por defecto es SQLite alojada en un disco temporal. En el plan gratuito, ese disco se borra con cada despliegue y al reactivar el servicio después de una suspensión por inactividad; por ello, los intentos registrados se pierden y tanto el contenido inicial como la cuenta del docente se crean de nuevo al iniciar la aplicación.
- El endpoint `GET /api/actividades` es público y expone el campo `respuesta_correcta` para mantener compatibilidad con el contrato de gestión de la historia H1; sin embargo, la pantalla de juego utiliza `GET /api/actividades/{id}/jugar`, que omite dicha respuesta.
- El número de aciertos de un intento es enviado por el navegador al finalizar la actividad y el servidor valida únicamente que los valores sean consistentes (`0 <= aciertos <= total`, `total >= 1`, `duracion_segundos >= 0`).
