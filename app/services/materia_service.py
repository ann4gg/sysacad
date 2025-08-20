from app.models import Materia
from app.repositories.materia_repositorio import MateriaRepository

class MateriaService:
    
    @staticmethod
    def crear(materia: Materia):
        MateriaRepository.crear(materia)
        return materia
    
    @staticmethod
    def buscar_por_id(id: int):
        return MateriaRepository.buscar_por_id(id)
    
    @staticmethod
    def buscar_todos():
        return MateriaRepository.buscar_todos()
    
    @staticmethod
    def actualizar( id: int,materia: Materia):
        return MateriaRepository.actualizar(id,materia)
    
    @staticmethod
    def borrar_por_id(id: int):
        return MateriaRepository.borrar(id)