from app.models.orientacion import Orientacion
from app import db

class OrientacionService:
    @staticmethod
    def buscar_todas():
        return Orientacion.query.all()

    @staticmethod
    def buscar_por_id(id):
        return Orientacion.query.get(id)

    @staticmethod
    def crear(data):
        orientacion = Orientacion(**data)
        db.session.add(orientacion)
        db.session.commit()
        return orientacion

    @staticmethod
    def borrar_por_id(id):
        orientacion = Orientacion.query.get(id)
        if not orientacion:
            return False
        db.session.delete(orientacion)
        db.session.commit()
        return True