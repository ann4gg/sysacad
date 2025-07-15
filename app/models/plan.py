from dataclasses import dataclass
from app import db

@dataclass
class Plan():
    __tablename__ = 'planes'
    nombre: str = db.Column(db.String(100), primary_key=True)
    fecha_inicio: str = db.Column(db.String(10), nullable=False)
    fecha_fin: str = db.Column(db.String(10), nullable=False)
    observacion: str = db.Column(db.String(100), nullable=True)
    id_orientacion: int = db.Column(db.Integer, db.ForeignKey('orientaciones.id'), nullable=False)
    
    # Relacion
    orientacion = db.relationship('Orientacion', back_populates='plan', lazy='dynamic')