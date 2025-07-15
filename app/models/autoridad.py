from dataclasses import dataclass 
from app import db

@dataclass
class Autoridad(db.Model):
    __tablename__ = 'autoridades'
    nombre: str = db.Column(db.String(100), nullable=False)
    cargo: str = db.Column(db.String(100), nullable=False)
    telefono: str = db.Column(db.String(20), nullable=False)
    email: str = db.Column(db.String(100), nullable=False)
    id_facultad: int = db.Column(db.Integer, db.ForeignKey('facultades.id'), primary_key=True)
    
    #Relaciones
    facultad = db.relationship('Facultad', back_populates='autoridades', uselist=False)