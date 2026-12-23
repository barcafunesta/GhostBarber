from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import session


from session import get_db 
from models.cliente import Cliente as ClienteDB
from schemas.cliente import Cliente, ClienteActualizar

router = APIRouter()