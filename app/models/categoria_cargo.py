from dataclasses import dataclass
from app import db


@dataclass
class CategoriaCargo():
    __tablename__ = 'categorias_cargos'
    nombre: str = db.Column(db.String(100), primary_key=True)
    id_cargo: int = db.Column(db.Integer, db.ForeignKey('cargos.id'), nullable=False)
    
    #Relaciones
    cargos = db.relationship('Cargo', back_populates='categoria', lazy='dynamic')
    
    