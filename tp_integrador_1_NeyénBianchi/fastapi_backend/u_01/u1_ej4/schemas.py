from pydantic import BaseModel

from pydantic import BaseModel

class ClienteBase(BaseModel):
    nombre:str
    email:str
    active:bool = True

#modelo para recibir datos
class ClienteCreate(ClienteBase):
    password:str

#modelo para enviar datos
class ClienteOut(ClienteBase):
    id:int