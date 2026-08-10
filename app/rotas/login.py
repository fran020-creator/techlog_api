import os
from fastapi import APIRouter, Depends, HTTPException, Form
from fastapi.requests import Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from app.banco_de_dados.usuario_repositorio import UsuarioRepositorio
from typing import Annotated
from app.dependencias import obter_usuario_repositorio

SESSION_TOKEN = os.getenv("SESSION_TOKEN", "token-senha")


router = APIRouter(
    prefix="/login"
)

templates = Jinja2Templates(directory="templates")


@router.get("/", response_class=HTMLResponse)
async def pagina_login(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="login.html"
    )


@router.post("/")
async def login(
    usuario_repositorio: Annotated[
        UsuarioRepositorio,
        Depends(obter_usuario_repositorio)
    ],
    request: Request,
    email: str = Form(...),
    senha: str = Form(...),
):
    usuario = await usuario_repositorio.buscar_usuario_por_email_senha(
        email,
        senha
    )

    if usuario:
        response = RedirectResponse(
            url="/",
            status_code=303
        )

        response.set_cookie(
            key="session_token",
            value=SESSION_TOKEN,
            httponly=True
        )

        return response

    return templates.TemplateResponse(
        request=request,
        name="login.html",
        context={
            "email": email,
            "senha": senha,
            "error": "Credenciais invalidas"
        }
    )