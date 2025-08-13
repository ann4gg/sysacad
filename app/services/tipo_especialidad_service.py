from app.models.tipo_especialidad import TipoEspecialidad
from app import db

class TipoEspecialidadService:
    @staticmethod
    def buscar_todas():
        return TipoEspecialidad.query.all()

    @staticmethod
    def buscar_por_id(id):
        return TipoEspecialidad.query.get(id)

    @staticmethod
    def crear(data):
        tipo_especialidad = TipoEspecialidad(**data)
        db.session.add(tipo_especialidad)
        db.session.commit()
        return tipo_especialidad

    @staticmethod
    def borrar_por_id(id):
        tipo_especialidad = TipoEspecialidad.query.get(id)
        if not tipo_especialidad:
            return False
        db.session.delete(tipo_especialidad)
        db.session.commit()
        return True