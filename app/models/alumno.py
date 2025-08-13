from dataclasses import dataclass
from app import db

@dataclass
class Alumno(db.Model):
    __tablename__ = 'alumnos'
    id: int = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre: str = db.Column(db.String(100), nullable=False)
    apellido: str = db.Column(db.String(100), nullable=False)
    dni: str = db.Column(db.String(20), nullable=False, unique=True)
    email: str = db.Column(db.String(100), nullable=False, unique=True)
    telefono: str = db.Column(db.String(20), nullable=True)
    direccion: str = db.Column(db.String(200), nullable=True)
    ciudad: str = db.Column(db.String(100), nullable=True)
    provincia: str = db.Column(db.String(100), nullable=True)
    pais: str = db.Column(db.String(100), nullable=True)