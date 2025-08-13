from app.models.especialidad import Especialidad
from app import db

class EspecialidadService:
    @staticmethod
    def buscar_todas():
        return Especialidad.query.all()

    @staticmethod
    def buscar_por_id(id):
        return Especialidad.query.get(id)

    @staticmethod
    def crear(data):
        especialidad = Especialidad(**data)
        db.session.add(especialidad)
        db.session.commit()
        return especialidad

    @staticmethod
    def borrar_por_id(id):
        especialidad = Especialidad.query.get(id)
        if not especialidad:
            return False
        db.session.delete(especialidad)
        db.session.commit()
        return True