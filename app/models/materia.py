from dataclasses import dataclass
from app import db

@dataclass
class Materia():
    __tablename__ = 'materias'
    nombre: str = db.Column(db.String(100), primary_key=True)
    codigo: str = db.Column(db.String(20), primary_key=True)
    observacion: str = db.Column(db.String(100), nullable=True)
    id_orientacion: int = db.Column(db.Integer, db.ForeignKey('orientaciones.id'), nullable=False)
    
    #relacion
    orientacion = db.relationship('Orientacion', back_populates='materia', lazy='dynamic')