"""Páginas HTML de la aplicación."""

from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Form, Request, status
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlmodel import select

from app import proyecto
from app.modelos import Actividad, Docente, Mision, Nino
from app.rutas.dependencias import SesionDep
from app.servicios import docentes as servicio_docentes
from app.servicios import juego as servicio_juego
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


def _nino_de_sesion(request: Request, sesion: SesionDep) -> Nino | None:
    nino_id = request.session.get("nino_id")
    if not nino_id:
        return None
    return sesion.get(Nino, nino_id)


@router.get("/juego", response_class=HTMLResponse)
def pagina_juego(request: Request, sesion: SesionDep):
    nino = _nino_de_sesion(request, sesion)
    if nino is None:
        return RedirectResponse(url="/entrar", status_code=status.HTTP_303_SEE_OTHER)
    misiones = sesion.exec(select(Mision).order_by(Mision.id)).all()
    todas_actividades = sesion.exec(
        select(Actividad).order_by(Actividad.orden, Actividad.id)
    ).all()
    ganadas = set(servicio_mecanica.insignias(sesion, nino.id))
    misiones_vista = []
    for mision in misiones:
        completadas, total = servicio_mecanica.progreso_mision(sesion, nino.id, mision.id)
        misiones_vista.append(
            {
                "id": mision.id,
                "nombre": mision.nombre,
                "historia": mision.historia,
                "completadas": completadas,
                "total": total,
                "insignia": mision.id in ganadas,
                "actividades": [a for a in todas_actividades if a.mision_id == mision.id],
            }
        )
    otras_actividades = [a for a in todas_actividades if a.mision_id is None]
    return plantillas.TemplateResponse(
        request,
        "juego.html",
        {
            "nino": nino,
            "misiones": misiones_vista,
            "otras_actividades": otras_actividades,
        },
    )


@router.get("/juego/{actividad_id}", response_class=HTMLResponse)
def pagina_jugar_actividad(actividad_id: int, request: Request, sesion: SesionDep):
    nino = _nino_de_sesion(request, sesion)
    if nino is None:
        return RedirectResponse(url="/entrar", status_code=status.HTTP_303_SEE_OTHER)
    actividad = servicio_juego.obtener_actividad_para_jugar(sesion, actividad_id)
    if actividad is None:
        return RedirectResponse(url="/juego", status_code=status.HTTP_303_SEE_OTHER)
    return plantillas.TemplateResponse(
        request,
        "jugar.html",
        {"nino": nino, "actividad": actividad},
    )


@router.post("/salir")
def salir_nino(request: Request):
    request.session.pop("nino_id", None)
    return RedirectResponse(url="/entrar", status_code=status.HTTP_303_SEE_OTHER)


@router.get("/docente/ingreso", response_class=HTMLResponse)
def pagina_docente_ingreso(request: Request):
    return plantillas.TemplateResponse(request, "docente_ingreso.html", {"aviso": None})


@router.post("/docente/ingreso")
def procesar_docente_ingreso(
    usuario: Annotated[str, Form()],
    contrasena: Annotated[str, Form()],
    request: Request,
    sesion: SesionDep,
):
    docente = servicio_docentes.autenticar(sesion, usuario, contrasena)
    if docente is None:
        return plantillas.TemplateResponse(
            request,
            "docente_ingreso.html",
            {"aviso": "Usuario o contraseña incorrectos."},
            status_code=status.HTTP_401_UNAUTHORIZED,
        )
    request.session["docente_id"] = docente.id
    return RedirectResponse(url="/docente/reporte", status_code=status.HTTP_303_SEE_OTHER)


def _docente_de_sesion(request: Request, sesion: SesionDep) -> Docente | None:
    docente_id = request.session.get("docente_id")
    if not docente_id:
        return None
    return sesion.get(Docente, docente_id)


@router.get("/docente/reporte", response_class=HTMLResponse)
def pagina_docente_reporte(
    request: Request, sesion: SesionDep, alias: str | None = None
):
    docente = _docente_de_sesion(request, sesion)
    if docente is None:
        return RedirectResponse(url="/docente/ingreso", status_code=status.HTTP_303_SEE_OTHER)
    filas = servicio_reporte.generar_reporte(sesion, alias)
    return plantillas.TemplateResponse(
        request,
        "reporte.html",
        {"filas": filas, "alias": alias or ""},
    )


@router.post("/docente/salir")
def salir_docente(request: Request):
    request.session.pop("docente_id", None)
    return RedirectResponse(url="/docente/ingreso", status_code=status.HTTP_303_SEE_OTHER)
