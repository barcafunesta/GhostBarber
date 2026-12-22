
from datetime import datetime

from sqlalchemy import String, DateTime, ForeignKey, func
from sqlalchemy.dialects.mysql import BIGINT #se importa dialectos BIGINT para que se interprete en MYSQL
from sqlalchemy.orm import Mapped, mapped_column #se importa de SQLAlchemy el ORM para el mapped y mapped_column


from models.base import Base #se trae base desde models para usarla aqui con SQLAlchemy



class Cliente(Base):

    __tablename__ = "cliente" #indica a que tabla de la base de datos vamos a representar+

    #Declaracion de las columnas de la base de datos

    id_cliente: Mapped[int] = mapped_column( #mappe_column define las columnas de la tabla
        BIGINT(unsigned=True),  #solo admite numeros positivos
        primary_key=True, 
        autoincrement=True
    )

    id_usuario: Mapped[int] = mapped_column(
        BIGINT(unsigned=True), 
        ForeignKey("usuario.id_usuario"),
        unique=True
    )

    nombre: Mapped[str] = mapped_column(
        String(60), 
        nullable=False
    )

    apellido: Mapped[str] = mapped_column(
        String(60),
        nullable=False
    )

    telefono: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True
    )

    created_at: Mapped[DateTime] = mapped_column(
        DateTime,
        nullable=False, # indica que el campo no debe quedar vacio
        server_default=func.current_timestamp()  #el dato lo da el servidor automaticamente
    )

    updated_at: Mapped[DateTime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp()
    )
