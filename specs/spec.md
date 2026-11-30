# Especificación del MVP

## Contexto

El cliente es una empresa que organiza clubes de lectura en colegios públicos y privados desde hace diez años. El problema que resuelve el producto es que muchos niños leen en voz alta sin dificultad, pero no comprenden lo que leen (no identifican al personaje principal ni qué pasó al final), y los docentes no alcanzan a evaluar a cada estudiante de forma individual entre una sesión del club y la siguiente.

El producto es una plataforma web lúdica del curso **Lectura** con la mecánica **Estrellas**, dirigida a dos roles: **docente** y **niño**. El niño accede con el código de su clase, su alias y un avatar (sin correo ni datos personales), lee cuentos cortos con preguntas de comprensión de 3 o 4 opciones y gana de 1 a 3 estrellas según su porcentaje de aciertos. El docente gestiona las actividades del curso y consulta el progreso y tiempo de lectura de cada niño.

## Historias de usuario

### H1. El docente gestiona las actividades del curso

Como docente, quiero crear, consultar, actualizar y eliminar actividades de lectura con sus preguntas, para organizar los cuentos que practica mi grupo.

**Criterios de aceptación**

- Dado que el docente envía una actividad con un título no vacío, un `orden` entero desde 1, un cuento en `descripcion` y al menos 5 preguntas con 3 o 4 opciones cada una y su `respuesta_correcta` incluida en `opciones`, cuando realiza `POST /api/actividades`, entonces la plataforma guarda la actividad y sus preguntas y responde código 201 con el `id` de la actividad y el `id` de cada pregunta.
- Dado que existen actividades registradas en distinto orden, cuando el docente consulta `GET /api/actividades`, entonces la plataforma responde código 200 con la lista ordenada ascendentemente por el campo `orden`, incluyendo las preguntas de cada actividad.
- Dado que el docente envía una actividad con el título vacío, menos de 5 preguntas, una pregunta con menos de 3 o más de 4 opciones, o una `respuesta_correcta` que no pertenece a `opciones`, cuando realiza `POST /api/actividades`, entonces la plataforma rechaza la solicitud con código 422.
- Dado que existe una actividad registrada con un `id` válido, cuando el docente realiza `PUT /api/actividades/{id}` con nuevos datos válidos o `DELETE /api/actividades/{id}`, entonces la actualización responde 200 reemplazando título, descripción, orden y preguntas, y la eliminación responde 204 borrando la actividad y todas sus preguntas; si el `id` no existe, responde 404.

### H2. La plataforma inicia con contenido del curso

Como docente, quiero que la plataforma cargue contenido inicial del curso Lectura al arrancar, para disponer desde el primer momento de una clase, niños ficticios y cuentos listos para usar.

**Criterios de aceptación**

- Dado que la base de datos no contiene ninguna clase registrada, cuando la aplicación inicia, entonces crea exactamente 1 clase con un `codigo` de 6 caracteres, 3 niños ficticios con alias no personales y avatar tomado de la lista permitida (`colibri`, `tortuga`, `delfin`, `jaguar`, `buho`, `rana`), y 3 actividades de Lectura con al menos 5 preguntas de 3 o 4 opciones cada una.
- Dado que ya existe al menos una clase en la base de datos, cuando la aplicación vuelve a iniciar o se ejecuta nuevamente la carga inicial, entonces conserva los registros existentes sin duplicar clases, niños ni actividades.

### H3. El niño entra con el código de la clase, su alias y un avatar

Como niño, quiero ingresar a la plataforma con el código de mi clase, mi alias y un avatar, para acceder a mis lecturas sin usar correo electrónico ni contraseña.

**Criterios de aceptación**

- Dado que el niño está en la pantalla de ingreso, cuando escribe un `codigo` de clase de 6 caracteres que existe en el sistema, entonces la plataforma muestra la lista de alias de los niños registrados en esa clase.
- Dado que el niño selecciona su alias de la clase y elige uno de los 6 avatares (`colibri`, `tortuga`, `delfin`, `jaguar`, `buho`, `rana`), cuando confirma su entrada, entonces ingresa a la vista de actividades del curso con ese alias y avatar asociados.
- Dado que el niño escribe un `codigo` de clase que no existe, cuando intenta ingresar, entonces la plataforma informa que el código no corresponde a ninguna clase y no permite el acceso.

### H4. El niño resuelve una actividad y sabe de inmediato si acertó

Como niño, quiero leer un cuento corto y responder sus preguntas recibiendo confirmación inmediata de cada respuesta, para saber si comprendí la lectura.

**Criterios de aceptación**

- Dado que el niño abre una actividad del curso Lectura, cuando inicia la lectura, entonces visualiza el cuento en la descripción de la actividad y responde secuencialmente sus preguntas de 3 o 4 opciones.
- Dado que el niño selecciona una opción en una pregunta, cuando envía su respuesta, entonces la plataforma le muestra de inmediato si acertó o no antes de continuar con la siguiente pregunta.
- Dado que el niño completa todas las preguntas de la actividad, cuando responde la última, entonces la plataforma registra un `Intento` con `aciertos`, `total`, `duracion_segundos` y `fecha`.

### H5. La plataforma aplica la regla de la mecánica

Como niño, quiero ganar estrellas según mis aciertos y conservar mi mejor puntaje al repetir una actividad, para saber qué tan bien resolví cada lectura.

**Criterios de aceptación**

- Dado que el niño termina una actividad con el 100 % de aciertos (por ejemplo, 5 de 5 preguntas), cuando se calcula su resultado, entonces gana 3 estrellas.
- Dado que el niño termina una actividad con un porcentaje de aciertos entre el 70 % y el 99 % (por ejemplo, 4 de 5 preguntas, equivalente al 80 %), cuando se calcula su resultado, entonces gana 2 estrellas.
- Dado que el niño termina una actividad con menos del 70 % de aciertos (por ejemplo, 3 de 5 preguntas, equivalente al 60 %, o 0 de 5), cuando se calcula su resultado, entonces gana 1 estrella.
- Dado que el niño ya obtuvo 3 estrellas en una actividad y la repite obteniendo 1 estrella, cuando termina el nuevo intento, entonces se conserva su mejor resultado de 3 estrellas y su total de estrellas acumulado corresponde a la suma de las mejores estrellas obtenidas en cada actividad.

### H6. El docente consulta el progreso de cada niño

Como docente, quiero consultar el progreso de cada niño de mi clase, para identificar cuántas estrellas lleva, cuánto tiempo ha practicado y qué actividades ha completado.

**Criterios de aceptación**

- Dado que un niño ha completado uno o más intentos en la clase, cuando el docente consulta su progreso, entonces visualiza las mejores estrellas obtenidas por el niño en cada actividad, su total de estrellas acumuladas, su tiempo total de juego (suma de `duracion_segundos` de todos sus intentos) y la cantidad de actividades completadas contadas sin repetir.
- Dado que varios niños han repetido actividades, cuando el docente revisa el resumen de la clase, entonces identifica qué actividades registran mayor número de repeticiones y cuál es el porcentaje de aciertos por actividad.

## Requisitos funcionales

| Código | Requisito | Historia |
| --- | --- | --- |
| RF1 | La API permite crear, listar (ordenadas por `orden`), consultar por `id`, actualizar reemplazando preguntas y eliminar actividades con sus preguntas. | H1 |
| RF2 | La API valida con esquemas de Pydantic que el título no sea vacío, haya mínimo 5 preguntas por actividad, cada pregunta tenga 3 o 4 opciones y `respuesta_correcta` pertenezca a `opciones`. | H1 |
| RF3 | Al iniciar la aplicación se ejecuta una carga inicial idempotente con 1 clase (código de 6 caracteres), 3 niños ficticios y 3 actividades de Lectura con 5 preguntas cada una. | H2 |
| RF4 | El ingreso del niño valida el código de clase de 6 caracteres, presenta los alias de la clase y permite elegir uno de los 6 avatares definidos. | H3 |
| RF5 | La ejecución de una actividad muestra el cuento, evalúa cada respuesta al instante y guarda el `Intento` al finalizar todas las preguntas. | H4 |
| RF6 | El cálculo de recompensa asigna 3 estrellas con 100 %, 2 estrellas de 70 % a 99 % y 1 estrella con menos de 70 %, conservando siempre el mejor resultado por actividad. | H5 |
| RF7 | El panel del docente calcula el tiempo total de juego sumando `duracion_segundos`, cuenta actividades completadas sin repetir y muestra las estrellas por niño y actividad. | H6 |

## Requisitos no funcionales

| Código | Requisito | Cómo se verifica |
| --- | --- | --- |
| RNF1 | Privacidad: no se almacenan correos electrónicos, contraseñas ni nombres reales de niños. | Revisión de modelos en `app/modelos/__init__.py` y datos en `app/datos_iniciales.py`. |
| RNF2 | Arquitectura en capas: las rutas no contienen lógica de negocio y usan `Annotated[Session, Depends(obtener_sesion)]`. | Inspección de `app/rutas/` y verificación con `ruff check .`. |
| RNF3 | Persistencia portable: compatibilidad con SQLite en desarrollo (`DATABASE_URL`) y PostgreSQL en producción. | Ejecución de pruebas en memoria con SQLite y despliegue en Render. |
| RNF4 | Calidad del código: sin errores de estilo ni pruebas fallidas. | Ejecución en verde de `ruff check .` y `pytest -v` en local y en CI. |
| RNF5 | Contenido comprensible para niños de 6 a 10 años, con textos cortos verificados manualmente. | Revisión pregunta por pregunta de las 15 preguntas iniciales. |

## Casos límite

- **Lista vacía de actividades:** `GET /api/actividades` responde código 200 con `[]` cuando no hay actividades registradas.
- **Actividad inexistente:** `GET`, `PUT` y `DELETE` sobre `/api/actividades/{id}` con un `id` inexistente responden código 404.
- **Reinicio repetido de la aplicación:** llamar varias veces a `cargar_datos_iniciales(sesion)` no genera errores de unicidad en `clase.codigo` ni duplica registros.
- **Cero aciertos:** terminar una actividad con 0 % de aciertos sigue otorgando 1 estrella (terminar siempre da al menos 1 estrella).
- **Repetición con menor puntaje:** obtener un porcentaje menor en un intento posterior nunca reduce las estrellas ya alcanzadas en esa actividad.

## Fuera de alcance

- Actividades distintas a preguntas de selección múltiple de 3 o 4 opciones con una sola respuesta correcta (por ejemplo, ordenar tres imágenes según lo que pasó en el cuento).
- Preguntas abiertas de opinión sin una única respuesta correcta verificable automáticamente.
- Lectura en voz alta (audio/síntesis de voz) e ilustraciones personalizadas cargadas para cada cuento en el MVP.
- Gestión de cuentas con contraseña para docentes o regeneración/revocación avanzada de códigos de clase en esta primera entrega de la API de actividades.
- Mecánicas de otros cursos (niveles con candado, misiones e insignias, memoria de parejas y racha diaria).

## Criterios de terminado

- `specs/spec.md`, `specs/respuestas-cliente.md` y `specs/plan.md` están completos y alineados con el encargo y las respuestas del cliente.
- Las 5 entidades del contrato (`Clase`, `Nino`, `Actividad`, `Pregunta`, `Intento`) existen en `app/modelos/__init__.py` con sus tablas creadas por `app/db.py`.
- La API CRUD de `/api/actividades` y la carga inicial del curso Lectura pasan todas las pruebas de `tests/aceptacion/` sin modificar ningún archivo de pruebas.
- `pytest -v` y `ruff check .` finalizan sin errores.

## Dudas abiertas

| Duda | Supuesto |
| --- | --- |
| ¿Cómo se crea, entrega, renueva o invalida el código de clase? | El docente dispone de un código único de 6 caracteres por clase que permanece activo durante el periodo escolar y puede regenerarlo desde su cuenta. |
| ¿Qué ayudas debe ofrecer la plataforma a los niños que leen despacio? | En una fase posterior al MVP, cada cuento tendrá un botón para escuchar la lectura en voz alta y otro para repetirla; en el MVP solo se muestran textos cortos. |
| ¿Cómo se determina que un niño tiene dificultades y cómo se clasifica el tipo de pregunta? | Se marcará como dificultad un tipo de pregunta cuando el niño obtenga menos del 60 % de aciertos en ese tipo dentro de las actividades realizadas. |
| ¿Qué cantidad máxima de texto corresponde a «no más de una pantalla» en distintos dispositivos? | Cada cuento tendrá como máximo 500 palabras y se probará en una pantalla móvil de 360 px de ancho sin desplazamiento horizontal. |
| ¿Qué límite de tiempo diario se espera que los niños dediquen a la lectura? | Se propondrán sesiones de 10 a 15 minutos diarios, con al menos un cuento y sus preguntas por sesión. |
| ¿Los docentes podrán agregar ilustraciones propias o solo usar el catálogo editorial? | En el MVP los cuentos solo almacenan texto en su descripción y sus preguntas con opciones; la carga de ilustraciones propias queda fuera de alcance. |
| ¿Cómo se visualizará el acumulado de estrellas en el perfil del niño? | El perfil mostrará el total de estrellas como un número y las estrellas obtenidas por actividad, sin crear competencia pública entre niños. |
