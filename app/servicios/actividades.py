"""Lógica de negocio para la gestión CRUD de actividades y sus preguntas."""

from collections import defaultdict

from sqlmodel import Session, select

from app.esquemas import (
    ActividadEntrada,
    ActividadSalida,
    PreguntaEntrada,
    PreguntaSalida,
)
from app.modelos import Actividad, Pregunta


def _a_salida(actividad: Actividad, preguntas: list[Pregunta]) -> ActividadSalida:
    """Convierte un registro de Actividad y sus preguntas al esquema de salida."""
    return ActividadSalida(
        id=actividad.id,
        titulo=actividad.titulo,
        descripcion=actividad.descripcion,
        orden=actividad.orden,
        preguntas=[PreguntaSalida.model_validate(p) for p in preguntas],
    )


def _preguntas_de_actividad(sesion: Session, actividad_id: int) -> list[Pregunta]:
    """Obtiene las preguntas de una actividad ordenadas por su identificador."""
    return list(
        sesion.exec(
            select(Pregunta)
            .where(Pregunta.actividad_id == actividad_id)
            .order_by(Pregunta.id)
        ).all()
    )


def _crear_preguntas(
    sesion: Session, actividad_id: int, preguntas: list[PreguntaEntrada]
) -> list[Pregunta]:
    """Instancia y agrega a la sesión las preguntas de una actividad."""
    nuevas = [
        Pregunta(
            enunciado=p.enunciado,
            opciones=p.opciones,
            respuesta_correcta=p.respuesta_correcta,
            actividad_id=actividad_id,
        )
        for p in preguntas
    ]
    sesion.add_all(nuevas)
    return nuevas


def _eliminar_preguntas(sesion: Session, actividad_id: int) -> None:
    """Elimina todas las preguntas asociadas a una actividad."""
    for pregunta in _preguntas_de_actividad(sesion, actividad_id):
        sesion.delete(pregunta)


def listar_actividades(sesion: Session) -> list[ActividadSalida]:
    """Devuelve todas las actividades ordenadas por el campo orden."""
    actividades = sesion.exec(
        select(Actividad).order_by(Actividad.orden, Actividad.id)
    ).all()
    preguntas = sesion.exec(select(Pregunta).order_by(Pregunta.id)).all()
    por_actividad: dict[int, list[Pregunta]] = defaultdict(list)
    for pregunta in preguntas:
        por_actividad[pregunta.actividad_id].append(pregunta)
    return [_a_salida(act, por_actividad[act.id]) for act in actividades if act.id is not None]


def obtener_actividad(sesion: Session, actividad_id: int) -> ActividadSalida | None:
    """Busca una actividad por su id y la devuelve con sus preguntas, o None."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None or actividad.id is None:
        return None
    return _a_salida(actividad, _preguntas_de_actividad(sesion, actividad.id))


def crear_actividad(sesion: Session, datos: ActividadEntrada) -> ActividadSalida:
    """Crea una nueva actividad junto con todas sus preguntas."""
    actividad = Actividad(
        titulo=datos.titulo,
        descripcion=datos.descripcion,
        orden=datos.orden,
    )
    sesion.add(actividad)
    sesion.flush()
    assert actividad.id is not None
    preguntas = _crear_preguntas(sesion, actividad.id, datos.preguntas)
    sesion.commit()
    sesion.refresh(actividad)
    for pregunta in preguntas:
        sesion.refresh(pregunta)
    return _a_salida(actividad, preguntas)


def actualizar_actividad(
    sesion: Session, actividad_id: int, datos: ActividadEntrada
) -> ActividadSalida | None:
    """Actualiza los datos de una actividad y reemplaza sus preguntas existentes."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None or actividad.id is None:
        return None
    actividad.titulo = datos.titulo
    actividad.descripcion = datos.descripcion
    actividad.orden = datos.orden
    _eliminar_preguntas(sesion, actividad.id)
    sesion.flush()
    preguntas = _crear_preguntas(sesion, actividad.id, datos.preguntas)
    sesion.commit()
    sesion.refresh(actividad)
    for pregunta in preguntas:
        sesion.refresh(pregunta)
    return _a_salida(actividad, preguntas)


def eliminar_actividad(sesion: Session, actividad_id: int) -> bool:
    """Elimina una actividad y todas sus preguntas; indica si existía."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None or actividad.id is None:
        return False
    _eliminar_preguntas(sesion, actividad.id)
    sesion.delete(actividad)
    sesion.commit()
    return True
