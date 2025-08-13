from app.models.alumno import Alumno
from app import db

class AlumnoService:
    @staticmethod
    def buscar_todos():
        return Alumno.query.all()

    @staticmethod
    def buscar_por_id(id_alumno):
        return Alumno.query.get(id_alumno)

    @staticmethod
    def crear(data):
        nuevo_alumno = Alumno(**data)
        db.session.add(nuevo_alumno)
        db.session.commit()
        return nuevo_alumno

    @staticmethod
    def borrar_por_id(id_alumno):
        alumno = Alumno.query.get(id_alumno)
        if alumno:
            db.session.delete(alumno)
            db.session.commit()
            return True
        return False
