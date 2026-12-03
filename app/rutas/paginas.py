"""Páginas HTML de la aplicación."""

from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Form, Request, status
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app import proyecto
from app.modelos import Actividad, Docente, Nino
from app.rutas.dependencias import SesionDep
from app.servicios import actividades as servicio_actividades
from app.servicios import docentes as servicio_docentes
from app.servicios import mecanica as servicio_mecanica
from app.servicios import ninos as servicio_ninos
from app.servicios import reporte as servicio_reporte

CARPETA_APP = Path(__file__).resolve().parent.parent
plantillas = Jinja2Templates(directory=CARPETA_APP / "templates")

router = APIRouter(include_in_schema=False)


@router.get("/", response_class=HTMLResponse)
def inicio(request: Request):
    return plantillas.TemplateResponse(
        request,
        "inicio.html",
        {
            "aprendiz": proyecto.APRENDIZ,
            "curso": proyecto.CURSO,
            "mecanica": proyecto.MECANICA,
            "version": proyecto.VERSION,
        },
    )


@router.get("/entrar", response_class=HTMLResponse)
def pagina_entrar(request: Request):
    return plantillas.TemplateResponse(
        request,
        "entrar.html",
        {"aviso": None, "codigo": ""},
    )


@router.post("/entrar")
def procesar_codigo(codigo: Annotated[str, Form()]):
    codigo_normalizado = codigo.strip().upper()
    return RedirectResponse(
        url=f"/entrar/{codigo_normalizado}",
        status_code=status.HTTP_303_SEE_OTHER,
    )


@router.get("/entrar/{codigo}", response_class=HTMLResponse)
def pagina_elegir(codigo: str, request: Request, sesion: SesionDep):
    codigo_normalizado = codigo.strip().upper()
    ninos = servicio_ninos.listar_ninos_por_clase(sesion, codigo_normalizado)
    if ninos is None:
        return plantillas.TemplateResponse(
            request,
            "entrar.html",
            {
                "aviso": f"No existe ninguna clase con el código {codigo_normalizado}.",
                "codigo": codigo_normalizado,
            },
        )
    return plantillas.TemplateResponse(
        request,
        "elegir.html",
        {
            "codigo": codigo_normalizado,
            "ninos": ninos,
            "avatares": servicio_ninos.AVATARES,
        },
    )


@router.post("/entrar/{codigo}")
def procesar_eleccion(
    codigo: str,
    nino_id: Annotated[int, Form()],
    avatar: Annotated[str, Form()],
    request: Request,
    sesion: SesionDep,
):
    codigo_normalizado = codigo.strip().upper()
    if avatar not in servicio_ninos.AVATARES:
        return RedirectResponse(
            url=f"/entrar/{codigo_normalizado}",
            status_code=status.HTTP_303_SEE_OTHER,
        )
    nino = servicio_ninos.ingresar_nino(sesion, codigo_normalizado, nino_id, avatar)
    if nino is None:
        return plantillas.TemplateResponse(
            request,
            "entrar.html",
            {
                "aviso": "No se pudo validar tu clase o alias. Intenta de nuevo.",
                "codigo": codigo_normalizado,
            },
        )
    request.session["nino_id"] = nino.id
    return RedirectResponse(url="/juego", status_code=status.HTTP_303_SEE_OTHER)


def _nino_en_sesion(request: Request, sesion: SesionDep) -> Nino | None:
    nino_id = request.session.get("nino_id")
    if nino_id is None:
        return None
    return sesion.get(Nino, nino_id)


@router.get("/juego", response_class=HTMLResponse)
def pagina_juego(request: Request, sesion: SesionDep):
    nino = _nino_en_sesion(request, sesion)
    if nino is None:
        return RedirectResponse(url="/entrar", status_code=status.HTTP_303_SEE_OTHER)
    assert nino.id is not None
    actividades = servicio_actividades.listar_actividades(sesion)
    progreso = servicio_mecanica.progreso(sesion, nino.id)
    return plantillas.TemplateResponse(
        request,
        "juego.html",
        {"nino": nino, "actividades": actividades, "progreso": progreso},
    )


@router.get("/juego/{actividad_id}", response_class=HTMLResponse)
def pagina_jugar(actividad_id: int, request: Request, sesion: SesionDep):
    nino = _nino_en_sesion(request, sesion)
    if nino is None:
        return RedirectResponse(url="/entrar", status_code=status.HTTP_303_SEE_OTHER)
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return RedirectResponse(url="/juego", status_code=status.HTTP_303_SEE_OTHER)
    return plantillas.TemplateResponse(
        request,
        "jugar.html",
        {"nino": nino, "actividad": actividad},
    )


@router.post("/salir")
def cerrar_sesion_nino(request: Request):
    request.session.pop("nino_id", None)
    return RedirectResponse(url="/entrar", status_code=status.HTTP_303_SEE_OTHER)


@router.get("/docente/ingreso", response_class=HTMLResponse)
def pagina_docente_ingreso(request: Request):
    return plantillas.TemplateResponse(
        request,
        "docente_ingreso.html",
        {"aviso": None},
    )


@router.post("/docente/ingreso")
def procesar_docente_ingreso(
    usuario: Annotated[str, Form()],
    contrasena: Annotated[str, Form()],
    request: Request,
    sesion: SesionDep,
):
    docente = servicio_docentes.autenticar(sesion, usuario, contrasena)
    if docente is None or docente.id is None:
        return plantillas.TemplateResponse(
            request,
            "docente_ingreso.html",
            {"aviso": "Usuario o contraseña incorrectos."},
        )
    request.session["docente_id"] = docente.id
    return RedirectResponse(url="/docente/reporte", status_code=status.HTTP_303_SEE_OTHER)


def _docente_en_sesion(request: Request, sesion: SesionDep) -> Docente | None:
    docente_id = request.session.get("docente_id")
    if docente_id is None:
        return None
    return sesion.get(Docente, docente_id)


@router.get("/docente/reporte", response_class=HTMLResponse)
def pagina_docente_reporte(
    request: Request,
    sesion: SesionDep,
    alias: str | None = None,
):
    docente = _docente_en_sesion(request, sesion)
    if docente is None:
        return RedirectResponse(
            url="/docente/ingreso",
            status_code=status.HTTP_303_SEE_OTHER,
        )
    filas = servicio_reporte.obtener_reporte(sesion, alias)
    return plantillas.TemplateResponse(
        request,
        "reporte.html",
        {"filas": filas, "alias": alias or ""},
    )


@router.post("/docente/salir")
def cerrar_sesion_docente(request: Request):
    request.session.pop("docente_id", None)
    return RedirectResponse(
        url="/docente/ingreso",
        status_code=status.HTTP_303_SEE_OTHER,
    )


@router.get("/sw.js")
def service_worker():
    """El service worker se sirve desde la raíz para controlar todo el sitio."""
    return FileResponse(
        CARPETA_APP / "static" / "sw.js",
        media_type="application/javascript",
        headers={"Cache-Control": "no-cache"},
    )
