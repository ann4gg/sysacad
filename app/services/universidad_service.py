from app.models.universidad import Universidad
from app import db

class UniversidadService:
    @staticmethod
    def buscar_todas():
        return Universidad.query.all()

    @staticmethod
    def buscar_por_id(id):
        return Universidad.query.get(id)

    @staticmethod
    def crear(data):
        universidad = Universidad(**data)
        db.session.add(universidad)
        db.session.commit()
        return universidad

    @staticmethod
    def borrar_por_id(id):
        universidad = Universidad.query.get(id)
        if not universidad:
            return False
        db.session.delete(universidad)
        db.session.commit()
        return True