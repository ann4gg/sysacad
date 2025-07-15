from dataclasses import dataclass
from app import db


@dataclass
class TipoDedicacion():
    __tablename__ = 'tipos_dedicacion'
    nombre: str = db.Column(db.String(100), primary_key=True)
    observacion: str = db.Column(db.String(100), nullable=True)
    id_cargo: str = db.Column(db.String(100), db.ForeignKey('cargos.nombre'), nullable=False)
    
    #Relacion
    cargos = db.relationship('Cargo', back_populates='tipo_dedicacion', lazy='dynamic')