from dataclasses import dataclass
from app import db

@dataclass
class Alumno(db.Model):
    __tablename__ = 'alumnos'
    numero_legajo: str = db.Column(db.String(20), nullable=False, unique=True, primary_key=True)  # Clave primaria única
    nombre: str = db.Column(db.String(100), nullable=False)
    apellido: str = db.Column(db.String(100), nullable=False)
    numero_documento: str = db.Column(db.String(20), nullable=False, unique=True)
    tipo_documento: str = db.Column(db.String(20), nullable=False)
    fecha_nacimiento: db.Column = db.Column(db.Date, nullable=False)
    sexo: str = db.Column(db.String(10), nullable=False)
    fecha_ingreso: db.Column = db.Column(db.Date, nullable=False)