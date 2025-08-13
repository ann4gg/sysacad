from app.models.materia import Materia
from app import db

class MateriaService:
    @staticmethod
    def buscar_todas():
        return Materia.query.all()

    @staticmethod
    def buscar_por_id(id):
        return Materia.query.get(id)

    @staticmethod
    def crear(data):
        materia = Materia(**data)
        db.session.add(materia)
        db.session.commit()
        return materia

    @staticmethod
    def borrar_por_id(id):
        materia = Materia.query.get(id)
        if not materia:
            return False
        db.session.delete(materia)
        db.session.commit()
        return True