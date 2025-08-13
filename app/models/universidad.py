from dataclasses import dataclass
from app import db

@dataclass
class Universidad(db.Model):
    __tablename__ = 'universidades'
    id: int = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre: str = db.Column(db.String(100), nullable=False, unique=True)
    direccion: str = db.Column(db.String(200), nullable=True)
    ciudad: str = db.Column(db.String(100), nullable=True)
    provincia: str = db.Column(db.String(100), nullable=True)
    pais: str = db.Column(db.String(100), nullable=True)
    telefono: str = db.Column(db.String(20), nullable=True)
    email: str = db.Column(db.String(100), nullable= True)