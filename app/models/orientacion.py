from dataclasses import dataclass
from app import db

@dataclass
class Orientacion():
    __tablename__ = 'orientaciones'
    nombre: str = db.Column(db.String(100), primary_key=True)
    especialidad: str = db.Column(db.String(100), primary_key=True)
    plan: str = db.Column(db.String(100), primary_key=True)
    materia: str = db.Column(db.String(100), primary_key=True)

