"""Endpoints REST para autenticación del docente."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request, status
from pydantic import BaseModel

from app.modelos import Docente
from app.rutas.dependencias import SesionDep, docente_actual
from app.servicios import docentes as servicio
from app.servicios import reporte as servicio_reporte

router = APIRouter(tags=["Docente"])

DocenteDep = Annotated[Docente, Depends(docente_actual)]


class DocenteIngresoEntrada(BaseModel):
    """Credenciales de ingreso del docente."""

    usuario: str
    contrasena: str


@router.post("/api/docente/ingreso")
def ingresar_docente(
    datos: DocenteIngresoEntrada,
    request: Request,
    sesion: SesionDep,
):
    """Autentica al docente y abre su sesión."""
    docente = servicio.autenticar(sesion, datos.usuario, datos.contrasena)
    if docente is None or docente.id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario o contraseña incorrectos",
        )
    request.session["docente_id"] = docente.id
    return {"usuario": docente.usuario}


@router.post("/api/docente/salida", status_code=status.HTTP_204_NO_CONTENT)
def salir_docente(request: Request):
    """Cierra la sesión del docente."""
    request.session.pop("docente_id", None)


@router.get("/api/reporte")
def obtener_reporte(
    sesion: SesionDep,
    _docente: DocenteDep,
    alias: str | None = None,
):
    """Devuelve el reporte de progreso por niño para el docente autenticado."""
    return servicio_reporte.obtener_reporte(sesion, alias)
