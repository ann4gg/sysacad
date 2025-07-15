from dataclasses import dataclass
from app import db
@dataclass
class Grado():
    __tablename__ = 'grados'
    nombre: str = db.Column(db.String(100), primary_key=True)
    sigla: str = db.Column(db.String(10), primary_key=True)
    duracion: int = db.Column(db.Integer, nullable=False)