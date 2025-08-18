from app.repositories.alumno_repository import AlumnoRepository
from app import db, cache
from app.models import Alumno

class AlumnoService:
    @staticmethod
    def buscar_todos():
        # Ejemplo con cache
        alumnos = cache.get("alumnos")
        if not alumnos:
            alumnos = AlumnoRepository.buscar_todos()
            cache.set("alumnos", alumnos)
        return alumnos

    @staticmethod
    def buscar_por_id(alumno_id: int):
        alumno = AlumnoRepository.buscar_por_id(alumno_id)
        if not alumno:
            raise ValueError(f"Alumno con id {alumno_id} no existe")
        return alumno

    @staticmethod
    def crear(data):
        # Validaciones antes de crear
        if "dni" not in data:
            raise ValueError("El DNI es obligatorio")

        alumno = AlumnoRepository.crear(data)
        return alumno

    @staticmethod
    def borrar_por_id(alumno_id: int):
        alumno = AlumnoRepository.buscar_por_id(alumno_id)
        if not alumno:
            raise ValueError("No existe el alumno para borrar")

        AlumnoRepository.borrar(alumno)
        return True
