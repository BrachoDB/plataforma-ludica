"""Lógica de negocio para el desarrollo del juego y registro de intentos."""

from sqlmodel import Session, select

from app.modelos import Actividad, Intento, Pregunta
from app.servicios.fechas import ahora_colombia
from app.servicios.mecanica import al_registrar_intento, estrellas_por_intento


def obtener_actividad_para_jugar(sesion: Session, actividad_id: int) -> dict | None:
    """Devuelve la actividad y sus preguntas sin incluir la respuesta correcta."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None
    preguntas = sesion.exec(
        select(Pregunta)
        .where(Pregunta.actividad_id == actividad_id)
        .order_by(Pregunta.id)
    ).all()
    return {
        "id": actividad.id,
        "titulo": actividad.titulo,
        "descripcion": actividad.descripcion,
        "preguntas": [
            {
                "id": pregunta.id,
                "enunciado": pregunta.enunciado,
                "opciones": pregunta.opciones,
            }
            for pregunta in preguntas
        ],
    }


def evaluar_respuesta(
    sesion: Session, actividad_id: int, pregunta_id: int, respuesta: str
) -> dict | None:
    """Comprueba si la respuesta dada coincide con la respuesta correcta en el servidor."""
    pregunta = sesion.exec(
        select(Pregunta).where(
            Pregunta.id == pregunta_id,
            Pregunta.actividad_id == actividad_id,
        )
    ).first()
    if pregunta is None:
        return None
    return {
        "correcta": pregunta.respuesta_correcta == respuesta,
        "respuesta_correcta": pregunta.respuesta_correcta,
    }


def registrar_intento(
    sesion: Session,
    nino_id: int,
    actividad_id: int,
    aciertos: int,
    total: int,
    duracion_segundos: int,
) -> dict | None:
    """Guarda un intento del niño con la fecha de Colombia y devuelve su resumen."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None
    intento = Intento(
        nino_id=nino_id,
        actividad_id=actividad_id,
        aciertos=aciertos,
        total=total,
        duracion_segundos=duracion_segundos,
        fecha=ahora_colombia(),
    )
    sesion.add(intento)
    sesion.commit()
    sesion.refresh(intento)
    al_registrar_intento(sesion, nino_id)
    porcentaje = round(aciertos * 100 / total)
    return {
        "id": intento.id,
        "actividad_id": intento.actividad_id,
        "aciertos": intento.aciertos,
        "total": intento.total,
        "porcentaje": porcentaje,
        "estrellas": estrellas_por_intento(aciertos, total),
        "fecha": intento.fecha,
    }
