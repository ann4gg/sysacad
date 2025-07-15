from dataclasses import dataclass
from app import db

@dataclass
class Especialidad():
    __tablename__ = 'especialidades'
    nombre: str = db.Column(db.String(100), primary_key=True)
    letra: str = db.Column(db.String(1), primary_key=True)
    observacion: str = db.Column(db.String(100), nullable=True)
    id_orientacion: int = db.Column(db.Integer, db.ForeignKey('orientaciones.id'), nullable=False)
    id_tipo_especialidad: int = db.Column(db.Integer, db.ForeignKey('tipos_especialidades.id'), nullable=False)

    # Relacion
    orientacion = db.relationship('Orientacion', back_populates='especialidad', lazy='dynamic')
    # Relacion con TipoEspecialidad
    tipo_especialidad = db.relationship('TipoEspecialidad', back_populates='especialidad', lazy='dynamic')
    