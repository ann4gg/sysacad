from app.models.autoridad import Autoridad
from app import db

class AutoridadService:
    @staticmethod
    def buscar_todas():
        return Autoridad.query.all()

    @staticmethod
    def buscar_por_id(id):
        return Autoridad.query.get(id)

    @staticmethod
    def crear(data):
        # Permite recibir un dict o un objeto Autoridad
        if isinstance(data, Autoridad):
            autoridad = data
        else:
            autoridad = Autoridad(**data)
        db.session.add(autoridad)
        db.session.commit()
        return autoridad

    @staticmethod
    def borrar_por_id(id):
        autoridad = Autoridad.query.get(id)
        if not autoridad:
            return False
        db.session.delete(autoridad)
        db.session.commit()
        return True
