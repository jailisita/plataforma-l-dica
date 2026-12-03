"""Páginas HTML de la aplicación."""

from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Form, Request, status
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app import proyecto
from app.rutas.dependencias import SesionDep
from app.servicios import ninos as servicio_ninos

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


@router.get("/sw.js")
def service_worker():
    """El service worker se sirve desde la raíz para controlar todo el sitio."""
    return FileResponse(
        CARPETA_APP / "static" / "sw.js",
        media_type="application/javascript",
        headers={"Cache-Control": "no-cache"},
    )


@router.get("/entrar", response_class=HTMLResponse)
def pagina_entrar(request: Request):
    return plantillas.TemplateResponse(request, "entrar.html", {"aviso": None})


@router.post("/entrar")
def procesar_codigo(codigo: Annotated[str, Form()]):
    codigo_limpio = codigo.strip().upper()
    return RedirectResponse(url=f"/entrar/{codigo_limpio}", status_code=status.HTTP_303_SEE_OTHER)


@router.get("/entrar/{codigo}", response_class=HTMLResponse)
def pagina_elegir(codigo: str, request: Request, sesion: SesionDep):
    codigo_limpio = codigo.strip().upper()
    ninos = servicio_ninos.listar_ninos_de_clase(sesion, codigo_limpio)
    if ninos is None:
        return plantillas.TemplateResponse(
            request,
            "entrar.html",
            {"aviso": f"No se encontró la clase {codigo_limpio}."},
        )
    return plantillas.TemplateResponse(
        request,
        "elegir.html",
        {
            "codigo": codigo_limpio,
            "ninos": ninos,
            "avatares": servicio_ninos.AVATARES,
            "aviso": None,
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
    codigo_limpio = codigo.strip().upper()
    nino = servicio_ninos.ingresar_nino(sesion, codigo_limpio, nino_id, avatar)
    if nino is None:
        return RedirectResponse(url="/entrar", status_code=status.HTTP_303_SEE_OTHER)
    request.session["nino_id"] = nino.id
    return RedirectResponse(url="/juego", status_code=status.HTTP_303_SEE_OTHER)
