from typing import Annotated

from fastapi import APIRouter,Depends

from app.modelos.cliente import Cliente
from app.banco_de_dados.cliente_repositorio import ClienteRepositorio
from app.dependencias import obter_cliente_repositorio

router = APIRouter(
    prefix="/clientes"
)
CLIENTE_LIST=[Cliente(id_=1,nome='rafael',email='raphael@gmail.com',telefone='12345677887'),
                Cliente(id_=2,nome='joao',email='joao@gmail.com',telefone='12345432487')]

@router.get("/",response_model=list[Cliente])
async def listar_clientes(cliente_repositorio:Annotated[ClienteRepositorio,Depends(obter_cliente_repositorio)]):
    return await cliente_repositorio.listar_clientes()


@router.get("{cliente_id}",response_model=Cliente | None)
async def obter_cliente(cliente_id:int):
    for cliente in CLIENTE_LIST:
        if cliente.id_ == cliente_id:
            return cliente
    return None