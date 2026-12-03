"""Lógica de negocio para el reporte de progreso del docente."""

from sqlmodel import Session, select

from app.modelos import Intento, Nino


def obtener_reporte(sesion: Session, alias: str | None = None) -> list[dict]:
    """Devuelve el resumen de progreso por niño, ordenado por alias y filtrado opcionalmente."""
    ninos = sesion.exec(select(Nino).order_by(Nino.alias)).all()
    filtro = alias.strip().lower() if alias else ""

    filas: list[dict] = []
    for nino in ninos:
        if filtro and filtro not in nino.alias.lower():
            continue
        assert nino.id is not None
        intentos = sesion.exec(select(Intento).where(Intento.nino_id == nino.id)).all()
        filas.append(
            {
                "nino_id": nino.id,
                "alias": nino.alias,
                "avatar": nino.avatar,
                "intentos": len(intentos),
                "actividades_completadas": len({i.actividad_id for i in intentos}),
                "tiempo_juego_segundos": sum(i.duracion_segundos for i in intentos),
            }
        )
    return filas
