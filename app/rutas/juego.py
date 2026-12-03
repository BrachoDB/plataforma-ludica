"""Endpoints REST para jugar actividades y registrar intentos."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field, model_validator

from app.modelos import Nino
from app.rutas.dependencias import SesionDep, nino_actual
from app.servicios import juego as servicio
from app.servicios import mecanica as servicio_mecanica

router = APIRouter(tags=["Juego"])

NinoDep = Annotated[Nino, Depends(nino_actual)]


class RespuestaEntrada(BaseModel):
    """Respuesta enviada por el niño para una pregunta."""

    pregunta_id: int
    respuesta: str


class IntentoEntrada(BaseModel):
    """Datos del intento finalizado por el niño."""

    actividad_id: int
    aciertos: int = Field(ge=0)
    total: int = Field(ge=1)
    duracion_segundos: int = Field(ge=0)

    @model_validator(mode="after")
    def validar_aciertos(self):
        if self.aciertos > self.total:
            raise ValueError("aciertos no puede ser mayor que total")
        return self


@router.get("/api/actividades/{actividad_id}/jugar")
def obtener_actividad_jugar(actividad_id: int, sesion: SesionDep, _nino: NinoDep):
    """Entrega la actividad y sus preguntas sin la respuesta correcta."""
    datos = servicio.obtener_actividad_para_jugar(sesion, actividad_id)
    if datos is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Actividad no encontrada",
        )
    return datos


@router.post("/api/actividades/{actividad_id}/respuestas")
def responder_pregunta(
    actividad_id: int,
    datos: RespuestaEntrada,
    sesion: SesionDep,
    _nino: NinoDep,
):
    """Evalúa la respuesta de una pregunta en el servidor."""
    resultado = servicio.evaluar_respuesta(
        sesion, actividad_id, datos.pregunta_id, datos.respuesta
    )
    if resultado is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pregunta no encontrada en esta actividad",
        )
    return resultado


@router.post("/api/intentos", status_code=status.HTTP_201_CREATED)
def crear_intento(datos: IntentoEntrada, sesion: SesionDep, nino: NinoDep):
    """Registra el intento del niño autenticado."""
    assert nino.id is not None
    resultado = servicio.registrar_intento(
        sesion,
        nino.id,
        datos.actividad_id,
        datos.aciertos,
        datos.total,
        datos.duracion_segundos,
    )
    if resultado is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Actividad no encontrada",
        )
    return resultado


@router.get("/api/progreso")
def obtener_progreso(sesion: SesionDep, nino: NinoDep):
    """Devuelve el progreso del niño autenticado según la mecánica del proyecto."""
    assert nino.id is not None
    return servicio_mecanica.progreso(sesion, nino.id)
