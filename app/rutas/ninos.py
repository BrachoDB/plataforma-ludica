"""Endpoints REST para la entrada del niño y manejo de su sesión."""

from typing import Annotated, Literal

from fastapi import APIRouter, Depends, HTTPException, Request, status
from pydantic import BaseModel

from app.modelos import Nino
from app.rutas.dependencias import SesionDep, nino_actual
from app.servicios import ninos as servicio

router = APIRouter(tags=["Niños"])

AvatarValido = Literal["colibri", "tortuga", "delfin", "jaguar", "buho", "rana"]


class IngresoNinoEntrada(BaseModel):
    """Datos para iniciar sesión como niño."""

    codigo: str
    nino_id: int
    avatar: AvatarValido


class NinoSalida(BaseModel):
    """Representación pública de un niño."""

    id: int
    alias: str
    avatar: str


def _a_nino_salida(nino: Nino) -> NinoSalida:
    assert nino.id is not None
    return NinoSalida(id=nino.id, alias=nino.alias, avatar=nino.avatar)


@router.get("/api/clases/{codigo}/ninos", response_model=list[NinoSalida])
def listar_ninos_clase(codigo: str, sesion: SesionDep):
    """Lista los niños de la clase ordenados por id o responde 404."""
    ninos = servicio.listar_ninos_por_clase(sesion, codigo)
    if ninos is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Clase no encontrada",
        )
    return [_a_nino_salida(nino) for nino in ninos]


@router.post("/api/ingreso", response_model=NinoSalida)
def ingresar(datos: IngresoNinoEntrada, request: Request, sesion: SesionDep):
    """Guarda el avatar elegido y abre la sesión del niño."""
    nino = servicio.ingresar_nino(sesion, datos.codigo, datos.nino_id, datos.avatar)
    if nino is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Clase o niño no encontrado",
        )
    request.session["nino_id"] = nino.id
    return _a_nino_salida(nino)


@router.get("/api/yo", response_model=NinoSalida)
def obtener_yo(nino: Annotated[Nino, Depends(nino_actual)]):
    """Devuelve el niño autenticado en la sesión actual."""
    return _a_nino_salida(nino)


@router.post("/api/salida", status_code=status.HTTP_204_NO_CONTENT)
def salir(request: Request):
    """Cierra la sesión del niño."""
    request.session.pop("nino_id", None)
