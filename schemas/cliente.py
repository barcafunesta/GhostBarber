from pydantic import BaseModel

class Cliente (BaseModel): #representa los datos que recibimos y validamos desde la API
    id_usuario: int
    nombre: str
    apellido: str
    telefono: str | None =  None


class ClienteActualizar(BaseModel):
    nombre: str
    apellido: str
    telefono: str