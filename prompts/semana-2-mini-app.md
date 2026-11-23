# Mini-aplicación de práctica: [Trivia de cultura general]
## Versión A
**Objetivo:** construir la mini-aplicación con un prompt de una línea.
**Herramienta y modelo:** Copilot con el modelo [Copilot].
**Prompt:** [Haz una app web de trivia con FastAPI.]
**Resultado:** [qué produjo, pruebas aprobadas X de N y errores de Ruff]
## Versión B
**Objetivo:** construir la misma aplicación con un prompt estructurado, AGENTS.md y
pruebas de aceptación.
**Herramienta y modelo:** Copilot con el modelo [Copilot].
**Prompt:** [## Rol
Actúa como desarrollador backend con experiencia en FastAPI, Jinja2 y pruebas con
pytest.
## Objetivo
Construir la mini-aplicación web [Trivia de cultura general] con estos requisitos:
[REQUISITOS]
## Contexto
Lee AGENTS.md. El contrato de la API está en tests/test_aceptacion.py: las rutas, los
nombres de los campos y los códigos de estado deben coincidir con esas pruebas.
## Restricciones
- Usa solo las dependencias de requirements.txt.
- Define las rutas en app/main.py y la lógica en app/servicios.py, sin importar
FastAPI en servicios.
- Guarda los datos en memoria, sin base de datos ni archivos.
- No modifiques tests/test_aceptacion.py.
- La página usa HTML, CSS y JavaScript sin librerías externas.
## Formato de salida
Antes de escribir código, muestra el plan con las rutas completas de los archivos que
vas a crear y espera mi aprobación. Al terminar, resume en una línea qué hace cada
archivo.
## Ejemplo
[EJEMPLO]
## Criterio de éxito
python -m pytest -v pasa todas las pruebas y ruff check . no reporta errores. Si
después de 3 intentos las pruebas no pasan, detente y explica el problema.]
**Resultado:** [qué produjo, cuántos intentos necesitó, pruebas aprobadas X de N y
errores de Ruff]
## Mejora
**Objetivo:** [la mejora del anexo, en una frase].
**Herramienta y modelo:** Copilot con el modelo [Copilot].
**Prompt:** [prompt exacto, dentro de un bloque de código]
**Resultado:** [qué produjo y qué hubo que corregir]
## Comparación
[Pruebas aprobadas, requisitos cumplidos y errores de Ruff de cada versión, y la
conclusión de la actividad 4.]