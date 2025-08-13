from app.models.especialidad import Especialidad
from app import db

class EspecialidadService:
    @staticmethod
    def buscar_todas():
        return Especialidad.query.all()

    @staticmethod
    def buscar_por_clave(nombre, letra):
        return Especialidad.query.filter_by(nombre=nombre, letra=letra).first()

    @staticmethod
    def crear_especialidad(data):
        nueva_especialidad = Especialidad(**data)
        db.session.add(nueva_especialidad)
        db.session.commit()
        return nueva_especialidad

    @staticmethod
    def borrar_por_clave(nombre, letra):
        especialidad = EspecialidadService.buscar_por_clave(nombre, letra)
        if especialidad:
            db.session.delete(especialidad)
            db.session.commit()
            return True
        return False