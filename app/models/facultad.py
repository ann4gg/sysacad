from dataclasses import dataclass 
from app import db
@dataclass
class Facultad():
    __tablename__ = 'facultades' 
    nombre: str = db.Column(db.String(100), primary_key=True)
    abreviatura : str = db.Column(db.String(10), nullable=False)
    directorio: str = db.Column(db.String(100), nullable=True) 
    sigla: str = db.Column(db.String(10), nullable=False)
    codigoPostal : str = db.Column(db.String(10), nullable=True)
    ciudad : str = db.Column(db.String(100), nullable=True)
    domicilio : str = db.Column(db.String(100), nullable=True)
    telefono : str = db.Column(db.String(20), nullable=True)
    contacto : str = db.Column(db.String(100), nullable=True)
    email : str = db.Column(db.String(100), nullable=True)