from app.models.grado import Grado
from app import db

class GradoService:
    @staticmethod
    def buscar_todas():
        return Grado.query.all()

    @staticmethod
    def buscar_por_id(id):
        return Grado.query.get(id)

    @staticmethod
    def crear(data):
        grado = Grado(**data)
        db.session.add(grado)
        db.session.commit()
        return grado

    @staticmethod
    def borrar_por_id(id):
        grado = Grado.query.get(id)
        if not grado:
            return False
        db.session.delete(grado)
        db.session.commit()
        return True
    