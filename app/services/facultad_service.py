from app.models.facultad import Facultad
from app import db

class FacultadService:
    @staticmethod
    def buscar_todas():
        return Facultad.query.all()

    @staticmethod
    def buscar_por_id(id):
        return Facultad.query.get(id)

    @staticmethod
    def crear(data):
        facultad = Facultad(**data)
        db.session.add(facultad)
        db.session.commit()
        return facultad

    @staticmethod
    def borrar_por_id(id):
        facultad = Facultad.query.get(id)
        if not facultad:
            return False
        db.session.delete(facultad)
        db.session.commit()
        return True