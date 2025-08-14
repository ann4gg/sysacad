from app.models.alumno import Alumno
from app import db

class AlumnoService:
    @staticmethod
    def buscar_todos():
        return Alumno.query.all()

    @staticmethod
    def buscar_por_id(alumno_id: int):
        return Alumno.query.get(alumno_id)

    @staticmethod
    def crear(data):
        nuevo_alumno = Alumno(**data)
        db.session.add(nuevo_alumno)
        db.session.commit()
        return nuevo_alumno

    @staticmethod
    def borrar_por_id(alumno_id: int):
        alumno = Alumno.query.get(alumno_id)
        if alumno:
            db.session.delete(alumno)
            db.session.commit()
            return True
        return False
