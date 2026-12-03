"""Carga inicial idempotente del curso Lectura."""

import os

from sqlmodel import Session, select

from app.modelos import Actividad, Clase, Docente, Nino, Pregunta
from app.servicios.docentes import crear_docente

ACTIVIDADES_INICIALES = [
    {
        "titulo": "El zorro y la iguana",
        "descripcion": (
            "En un bosque seco del Caribe colombiano vivía una iguana verde sobre las ramas "
            "altas de una ceiba. Cada mañana cuidaba con paciencia las semillas que caían al "
            "suelo. Un zorro curioso pasó por allí y le preguntó por qué guardaba tantas "
            "semillas si ya tenía hojas frescas para comer. La iguana sonrió y le explicó que "
            "cada semilla protegida se convertía en un árbol nuevo para dar sombra y refugio "
            "a todos los animales del bosque. Desde ese día, el zorro también ayudó a cuidar "
            "las semillas."
        ),
        "orden": 1,
        "preguntas": [
            {
                "enunciado": "¿Dónde vivía la iguana?",
                "opciones": [
                    "En una cueva oscura",
                    "Sobre las ramas de una ceiba",
                    "Debajo de una piedra",
                    "En la orilla de un lago",
                ],
                "respuesta_correcta": "Sobre las ramas de una ceiba",
            },
            {
                "enunciado": "¿Qué animal conversó con la iguana en el bosque?",
                "opciones": [
                    "Un zorro curioso",
                    "Un oso dormilón",
                    "Un tucán cantor",
                ],
                "respuesta_correcta": "Un zorro curioso",
            },
            {
                "enunciado": "¿Qué cuidaba la iguana cada mañana?",
                "opciones": [
                    "Las flores rojas",
                    "Las semillas del suelo",
                    "Los nidos vacíos",
                ],
                "respuesta_correcta": "Las semillas del suelo",
            },
            {
                "enunciado": "¿Por qué cuidaba la iguana tantas semillas?",
                "opciones": [
                    "Para venderlas en el pueblo",
                    "Para esconderlas del zorro",
                    "Para que crecieran árboles nuevos que dieran sombra y refugio",
                ],
                "respuesta_correcta": (
                    "Para que crecieran árboles nuevos que dieran sombra y refugio"
                ),
            },
            {
                "enunciado": "¿Qué hizo el zorro al final del cuento?",
                "opciones": [
                    "Se marchó sin escuchar a la iguana",
                    "También ayudó a cuidar las semillas",
                    "Se subió a dormir en la ceiba",
                ],
                "respuesta_correcta": "También ayudó a cuidar las semillas",
            },
        ],
    },
    {
        "titulo": "La barca del río Atrato",
        "descripcion": (
            "En las aguas tranquilas del río Atrato, la rana Lulú construyó una pequeña barca "
            "con una hoja grande de bijao. Quería llevar frutas dulces hasta la orilla donde "
            "vivía su abuela tortuga. A mitad del camino comenzó a llover fuerte y el viento "
            "empujó la hoja hacia unas rocas. Entonces apareció un delfín rosado que nadó "
            "despacio junto a la barca y la guió con cuidado hasta la orilla segura."
        ),
        "orden": 2,
        "preguntas": [
            {
                "enunciado": "¿Con qué material construyó su barca la rana Lulú?",
                "opciones": [
                    "Con una rama de pino",
                    "Con una hoja grande de bijao",
                    "Con un tronco hueco",
                    "Con papel de periódico",
                ],
                "respuesta_correcta": "Con una hoja grande de bijao",
            },
            {
                "enunciado": "¿Para quién llevaba frutas dulces la rana Lulú?",
                "opciones": [
                    "Para su abuela tortuga",
                    "Para un grupo de peces",
                    "Para una garza viajera",
                ],
                "respuesta_correcta": "Para su abuela tortuga",
            },
            {
                "enunciado": "¿Qué dificultad ocurrió a mitad del camino?",
                "opciones": [
                    "Se rompió el remo de madera",
                    "Comenzó a llover fuerte y el viento empujó la barca",
                    "El río se quedó sin agua",
                ],
                "respuesta_correcta": "Comenzó a llover fuerte y el viento empujó la barca",
            },
            {
                "enunciado": "¿Quién ayudó a la rana a llegar a la orilla segura?",
                "opciones": [
                    "Un cangrejo gigante",
                    "Una nutria veloz",
                    "Un delfín rosado",
                ],
                "respuesta_correcta": "Un delfín rosado",
            },
            {
                "enunciado": "¿Qué enseñanza deja esta historia sobre el trabajo en equipo?",
                "opciones": [
                    "Que recibir ayuda en un momento difícil permite llegar a salvo",
                    "Que nunca se deben compartir las frutas",
                    "Que es mejor viajar cuando hay tormenta",
                ],
                "respuesta_correcta": (
                    "Que recibir ayuda en un momento difícil permite llegar a salvo"
                ),
            },
        ],
    },
    {
        "titulo": "El concierto de la montaña andina",
        "descripcion": (
            "En lo alto de la montaña andina, el colibrí Tito organizó un concierto de "
            "bienvenida para el amanecer. Invitó al búho cantor, que tocaba flauta con el "
            "viento, y a la lagartija azul, que marcaba el ritmo sobre un tambor de madera. "
            "Cuando salió el sol entre la neblina, los tres amigos tocaron juntos tan "
            "alegremente que todas las flores del páramo abrieron sus pétalos para escuchar."
        ),
        "orden": 3,
        "preguntas": [
            {
                "enunciado": "¿Qué organizó el colibrí Tito en la montaña andina?",
                "opciones": [
                    "Una carrera entre árboles",
                    "Un concierto de bienvenida para el amanecer",
                    "Un picnic nocturno",
                ],
                "respuesta_correcta": "Un concierto de bienvenida para el amanecer",
            },
            {
                "enunciado": "¿Qué instrumento tocaba el búho cantor?",
                "opciones": [
                    "Un tambor de madera",
                    "Una flauta con el viento",
                    "Unas maracas de semillas",
                ],
                "respuesta_correcta": "Una flauta con el viento",
            },
            {
                "enunciado": "¿Qué hacía la lagartija azul durante el concierto?",
                "opciones": [
                    "Dormía bajo una piedra",
                    "Marcaba el ritmo sobre un tambor de madera",
                    "Recogía gotas de rocío",
                ],
                "respuesta_correcta": "Marcaba el ritmo sobre un tambor de madera",
            },
            {
                "enunciado": "¿En qué momento del día empezó a sonar la música de los amigos?",
                "opciones": [
                    "Al salir el sol entre la neblina",
                    "A la medianoche",
                    "Al caer la tarde",
                ],
                "respuesta_correcta": "Al salir el sol entre la neblina",
            },
            {
                "enunciado": "¿Qué pasó en el páramo cuando los tres amigos tocaron juntos?",
                "opciones": [
                    "Todas las flores abrieron sus pétalos para escuchar",
                    "Empezó a caer nieve sobre los árboles",
                    "Los animales se escondieron del ruido",
                ],
                "respuesta_correcta": "Todas las flores abrieron sus pétalos para escuchar",
            },
        ],
    },
]

NINOS_INICIALES = [
    {"alias": "Colibrí Veloz", "avatar": "colibri"},
    {"alias": "Tortuga Sabia", "avatar": "tortuga"},
    {"alias": "Delfín Alegre", "avatar": "delfin"},
]


def cargar_datos_iniciales(sesion: Session) -> None:
    """Inserta una clase, tres niños y tres actividades si la base está vacía."""
    if sesion.exec(select(Clase)).first() is not None:
        return

    clase = Clase(nombre="Club de Lectura 3A", codigo="LEC301")
    sesion.add(clase)
    sesion.flush()
    assert clase.id is not None

    for datos_nino in NINOS_INICIALES:
        sesion.add(
            Nino(
                alias=datos_nino["alias"],
                avatar=datos_nino["avatar"],
                clase_id=clase.id,
            )
        )

    for datos_act in ACTIVIDADES_INICIALES:
        actividad = Actividad(
            titulo=datos_act["titulo"],
            descripcion=datos_act["descripcion"],
            orden=datos_act["orden"],
        )
        sesion.add(actividad)
        sesion.flush()
        assert actividad.id is not None

        for datos_preg in datos_act["preguntas"]:
            sesion.add(
                Pregunta(
                    enunciado=datos_preg["enunciado"],
                    opciones=datos_preg["opciones"],
                    respuesta_correcta=datos_preg["respuesta_correcta"],
                    actividad_id=actividad.id,
                )
            )

    sesion.commit()


def cargar_docente_inicial(sesion: Session) -> None:
    """Crea el usuario docente inicial desde DOCENTE_CONTRASENA si no existe ningún docente."""
    contrasena = os.getenv("DOCENTE_CONTRASENA")
    if not contrasena:
        return
    if sesion.exec(select(Docente)).first() is not None:
        return
    crear_docente(sesion, "docente", contrasena)
