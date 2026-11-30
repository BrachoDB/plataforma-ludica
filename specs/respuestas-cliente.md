# Respuestas del cliente

Curso: Lectura. Mecánica: Estrellas.

## Para todas las mecánicas

- **Actividad:** grupo de preguntas del curso, con un mínimo de 5. Cada pregunta tiene un enunciado, de 3 a 4 opciones y una sola respuesta correcta.
- **Intento:** registro que se crea cuando un niño termina una actividad completa. Guarda los aciertos, el total de preguntas, la duración en segundos y la fecha.
- **Porcentaje de aciertos:** aciertos dividido por el total de preguntas, multiplicado por 100.
- **Contenido inicial:** al iniciar, la aplicación carga una clase de ejemplo, 3 actividades de 5 preguntas del curso y 3 niños ficticios, solo si la base de datos está vacía.
- **Entrada del niño:** el niño escribe el código de la clase, elige su alias en la lista de niños de esa clase y elige uno de los 6 avatares.
- **Métricas del docente:** el tiempo de juego es la suma de la duración de los intentos; las actividades completadas se cuentan sin repetir.

## Avatares

Los 6 avatares se identifican con estos valores, que se guardan en el campo `avatar`: `colibri`, `tortuga`, `delfin`, `jaguar`, `buho` y `rana`.

## A.2 Estrellas

- Un intento con 100 % de aciertos da 3 estrellas; de 70 % a 99 %, 2 estrellas; menos de 70 %, 1 estrella. Terminar la actividad siempre da al menos 1 estrella.
- Al repetir una actividad se conserva el mejor resultado.
- El total de estrellas del niño es la suma de las mejores estrellas de cada actividad.
- **Ejemplos:** 5 de 5 aciertos dan 3 estrellas; 4 de 5 (80 %), 2 estrellas; 3 de 5 (60 %), 1 estrella.
