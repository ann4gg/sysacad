from dataclasses import dataclass
from app import db

@dataclass
class Departamento():
    __tablename__ = 'departamentos'
    nombre: str = db.Column(db.String(100), primary_key=True)