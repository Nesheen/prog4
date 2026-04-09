from http import client

from fastapi import HTTPException, status
from schemas import ClienteCreate

db_clientes =[
    {"id": 1, "nombre": "Juan Perez", "email": "juan@email.com", "password": "123", "activo": True},
    {"id": 2, "nombre": "Ana Gomez", "email": "ana@email.com", "password": "abc", "activo": False}
    ]

def obtener_clientes(limit:int=10,solo_activos:bool=False):
    resultado = db_clientes
    if solo_activos:
        resultado = [c for c in resultado if c["activo"]]
    return resultado[:limit]

def obtener_cliente(cliente_id:id):
    cliente = next((c for c in db_clientes if c["id"] == cliente_id),None)
    if not cliente:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="No se encontro al cliente")
    return cliente

def crear_cliente(cliente:ClienteCreate):
    nuevo_id = len(db_clientes) +1
    nuevo_cliente =cliente.model_dump()
    nuevo_cliente["id"] = nuevo_id
    db_clientes.append(nuevo_cliente)
    return nuevo_cliente