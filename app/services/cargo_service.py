from app.models.cargo import Cargo
from app import db

class CargoService:
    @staticmethod
    def buscar_todos():
        return Cargo.query.all()

    @staticmethod
    def buscar_por_nombre(nombre):
        return Cargo.query.get(nombre)

    @staticmethod
    def crear(data):
        cargo = Cargo(**data)
        db.session.add(cargo)
        db.session.commit()
        return cargo

    @staticmethod
    def borrar_por_nombre(nombre):
        cargo = Cargo.query.get(nombre)
        if not cargo:
            return False
        db.session.delete(cargo)
        db.session.commit()
        return True