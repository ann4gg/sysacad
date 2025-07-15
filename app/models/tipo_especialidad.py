from dataclasses import dataclass
from app import db


@dataclass
class TipoEspecialidad():
    __tablename__ = 'tipos_especialidad'
    nombre: str = db.Column(db.String(100), primary_key=True)
    nivel: str = db.Column(db.String(100), nullable=True)
    id_especialidad: int = db.Column(db.Integer, db.ForeignKey('especialidades.id'), nullable=False)
    
    #Relacion
    especialidad = db.relationship('Especialidad', back_populates='tipo_especialidad', lazy='dynamic')
    