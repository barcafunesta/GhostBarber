from sqlalchemy.orm import sessionmaker
from database import engine

SessionLocal = sessionmaker( #herramiento de SQLAlchemy para crear las sesiones
    bind=engine, #conecta las sessiones con el motor de base de datos
    autoflush=False, #  evita que SQLAlchemy sincronice automaticamente ciertos campos pendientes antes de ejecutar
    autocommit=False # evita confirma auntomaticamente las transacciones
)  


def get_db ():
    db = SessionLocal() #get_db es la creacion de la sesion donde se crea cada sesion

    try:
        yield db #entrega la sesion, solo se activa cuando es necesaria.
    finally:

        db.close () #se cierra si incluso hay un error