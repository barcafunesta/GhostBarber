#librerias externas
from fastapi import FastAPI, Depends, HTTPException #Depends funcion que proporciona inyeccion de dependecias, En lugar de que cada endpoint tenga que crear su propia sesión de base de datos, le pedimos a FastAPI que se encargue de proporcionársela.
from pydantic import BaseModel
from sqlalchemy.orm import session
#librerias del proyecto propio
from session import get_db #definen como crear, entrgar y cerrar la sesion y depends le indica a la FASTApi que debe obtener y proporcionar dependencias
from models.cliente import Cliente as ClienteDB
from schemas.cliente import ClienteActualizar,Cliente 


from models import Cliente, Usuario
from models.base import Base

app = FastAPI()


@app.get("/")
def inicio():
    return {"mensaje": "Hola, Barbería API"}


@app.get("/hola/{nombre}")
def saludar(nombre: str):
    return {"mensaje": f"Hola {nombre}"}


class Cliente(BaseModel):
    id_usuario: int
    nombre: str
    apellido: str
    telefono: str | None = None


@app.post("/clientes")
def crear_cliente(
    cliente: Cliente,
    db: session = Depends(get_db)
    ):

    nuevo_cliente = ClienteDB(
    id_usuario=cliente.id_usuario,
    nombre=cliente.nombre,
    apellido=cliente.apellido,
    telefono=cliente.telefono
    )

    db.add(nuevo_cliente) #agregar el objeto a la sesion
    db.commit() #confirmar la transaccion y guardar los cambios en la base de datos
    db.refresh(nuevo_cliente)

    return nuevo_cliente

@app.get("/clientes")
def listar_cliente(db:session = Depends(get_db)):

    clientes = db.query(ClienteDB).all()
   
    return clientes


print(Base.metadata.tables.keys())

@app.get("/clientes/{id_cliente}")
def obtener_cliente(
    id_cliente: int,
    db: session = Depends(get_db)
):
    cliente = db.query(ClienteDB).filter(
        ClienteDB.id_cliente == id_cliente
    ).first()

    if cliente is None:
        raise HTTPException(
            status_code=404,
            detail="Cliente no encontrado"
        )

    return cliente


@app.put("/clientes/{id_cliente}")
def actualizar_cliente(
    id_cliente: int,
    cliente: ClienteActualizar,
    db: session = Depends(get_db)
):
    cliente_db = db.query(ClienteDB).filter(
        ClienteDB.id_cliente == id_cliente
    ).first()

    if cliente_db is None:
        raise HTTPException(
            status_code=404,
            detail="Cliente no encontrado"
        )

    cliente_db.nombre = cliente.nombre
    cliente_db.apellido = cliente.apellido
    cliente_db.telefono = cliente.telefono

    db.commit()
    db.refresh(cliente_db)

    return(cliente_db)


@app.delete("/clientes/{id_cliente}")
def eliminar_cliente(
        id_cliente:int,
        db: session = Depends(get_db)
):
    cliente_db = db.query(ClienteDB).filter( #cliente_db es la variable que tenemos dentro de la funcion que estamos creando
        ClienteDB.id_cliente == id_cliente #clienteDB es la representacion de la tabla cliente desde SQLAlchemy que se importa desde models
    ).first()

    if cliente_db is None:
        raise HTTPException(
            status_code=404,
            detail="Cliente no encontrado"
        )

    db.delete(cliente_db)
    db.commit()

    return{
        "mensaje":"Cliente eliminado correctamente"
    }
