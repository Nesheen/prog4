from email.policy import HTTP

from fastapi import APIRouter, Query, status
from typing import List
import service
from schemas import ClienteCreate, ClienteOut

router = APIRouter(prefix="/clientes",tags=["Clientes"])

@router.get("/",response_model=List[ClienteOut],status_code=status.HTTP_200_OK)
async def listar_clientes(
    limit: int = Query(10, description="Límite de resultados"),
    solo_activos:bool = Query(False,description="Mostrar solo clientes")
):
    return service.obtener_clientes(limit=limit,solo_activos=solo_activos)

@router.get("/{cliente_id}", response_model=ClienteOut, status_code=status.HTTP_200_OK)
async def obtener_cliente(cliente_id: int):
    return service.obtener_cliente(cliente_id)

@router.post("/", response_model=ClienteOut, status_code=status.HTTP_201_CREATED)
async def crear_cliente(cliente: ClienteCreate):
    return service.crear_cliente(cliente)