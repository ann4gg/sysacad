from app.repositories import AlumnoRepository
from app import db

"""
Debemos agregar buscar alumno por legajo y dni, tambien agregar para
obtener certificados de alumno, y actualizar alumno.
"""

class AlumnoService:
    
    @staticmethod
    def crear_alumno(alumno):
        """
        Crea un nuevo alumno
        :param alumno: Objeto Alumno a crear.
        :return: Objeto Alumno creado.
        """
        return AlumnoRepository.crear_alumno(alumno)
    
    @staticmethod
    def buscar_todos():
        return AlumnoRepository.buscar_todos()
    
    @staticmethod
    def buscar_alumno_id(alumno_id):
        return AlumnoRepository.buscar_alumno_id(alumno_id)
