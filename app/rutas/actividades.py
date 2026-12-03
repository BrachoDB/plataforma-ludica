"""Endpoints REST para la gestión de actividades del curso."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from app.esquemas import ActividadEntrada, ActividadSalida
from app.modelos import Docente
from app.rutas.dependencias import SesionDep, docente_actual
from app.servicios import actividades as servicio

router = APIRouter(prefix="/api/actividades", tags=["Actividades"])

DocenteDep = Annotated[Docente, Depends(docente_actual)]


@router.get("", response_model=list[ActividadSalida])
def listar_actividades(sesion: SesionDep):
    """Lista las actividades del curso ordenadas ascendentemente por orden."""
    return servicio.listar_actividades(sesion)


@router.post("", response_model=ActividadSalida, status_code=status.HTTP_201_CREATED)
def crear_actividad(datos: ActividadEntrada, sesion: SesionDep, _docente: DocenteDep):
    """Crea una actividad nueva junto con sus preguntas."""
    return servicio.crear_actividad(sesion, datos)


@router.get("/{actividad_id}", response_model=ActividadSalida)
def obtener_actividad(actividad_id: int, sesion: SesionDep):
    """Obtiene una actividad por su identificador o responde 404."""
    actividad = servicio.obtener_actividad(sesion, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Actividad no encontrada")
    return actividad


@router.put("/{actividad_id}", response_model=ActividadSalida)
def actualizar_actividad(
    actividad_id: int, datos: ActividadEntrada, sesion: SesionDep, _docente: DocenteDep
):
    """Actualiza una actividad y reemplaza sus preguntas o responde 404."""
    actividad = servicio.actualizar_actividad(sesion, actividad_id, datos)
    if actividad is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Actividad no encontrada")
    return actividad


@router.delete("/{actividad_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_actividad(actividad_id: int, sesion: SesionDep, _docente: DocenteDep):
    """Elimina una actividad y sus preguntas o responde 404."""
    if not servicio.eliminar_actividad(sesion, actividad_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Actividad no encontrada")
