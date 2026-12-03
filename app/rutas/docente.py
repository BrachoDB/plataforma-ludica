"""Endpoints REST para autenticación del docente."""

from fastapi import APIRouter, HTTPException, Request, status
from pydantic import BaseModel

from app.rutas.dependencias import SesionDep
from app.servicios import docentes as servicio

router = APIRouter(tags=["Docente"])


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
