"""Regla de negocio de la mecánica Estrellas."""

from sqlmodel import Session, select

from app.modelos import Intento

UMBRAL_TRES_ESTRELLAS = 100
UMBRAL_DOS_ESTRELLAS = 70


def estrellas_por_intento(aciertos: int, total: int) -> int:
    """Calcula las estrellas ganadas en un intento según el porcentaje de aciertos."""
    if total <= 0:
        return 1
    if aciertos * 100 >= total * UMBRAL_TRES_ESTRELLAS:
        return 3
    if aciertos * 100 >= total * UMBRAL_DOS_ESTRELLAS:
        return 2
    return 1


def estrellas_por_actividad(sesion: Session, nino_id: int) -> dict[int, int]:
    """Devuelve la mejor cantidad de estrellas obtenida por el niño en cada actividad."""
    intentos = sesion.exec(select(Intento).where(Intento.nino_id == nino_id)).all()
    mejores: dict[int, int] = {}
    for intento in intentos:
        estrellas = estrellas_por_intento(intento.aciertos, intento.total)
        actual = mejores.get(intento.actividad_id, 0)
        if estrellas > actual:
            mejores[intento.actividad_id] = estrellas
    return mejores


def total_estrellas(sesion: Session, nino_id: int) -> int:
    """Devuelve la suma de las mejores estrellas de cada actividad jugada por el niño."""
    return sum(estrellas_por_actividad(sesion, nino_id).values())


def al_registrar_intento(sesion: Session, nino_id: int) -> None:
    """Enganche ejecutado tras guardar un intento; en Estrellas no requiere persistir estado."""
    return None


def progreso(sesion: Session, nino_id: int) -> dict:
    """Devuelve el estado de progreso de Estrellas para el niño."""
    por_actividad = estrellas_por_actividad(sesion, nino_id)
    return {
        "estrellas": {str(act_id): est for act_id, est in por_actividad.items()},
        "total": sum(por_actividad.values()),
    }
