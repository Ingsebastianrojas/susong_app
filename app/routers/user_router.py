from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import Usuario
from app.schemas.user_schema import UserCreate

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get("/")
def obtener_usuarios(db: Session = Depends(get_db)):
    usuarios = db.query(Usuario).all()
    return usuarios


@router.post("/")
def crear_usuario(usuario: UserCreate, db: Session = Depends(get_db)):

    nuevo_usuario = Usuario(
        nombre=usuario.nombre,
        email=usuario.email,
        password=usuario.password
    )

    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario)

    return nuevo_usuario