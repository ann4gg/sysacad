from app.models import TipoDedicacion
from app.repositories.tipo_dedicacion import TipoDedicacionRepository

class TipoDedicacionService:
    
    @staticmethod
    def crear(tipo_dedicacion: TipoDedicacion):
        TipoDedicacionRepository.crear(tipo_dedicacion)
        return tipo_dedicacion
    
    @staticmethod
    def buscar_por_id(id: int):
        return TipoDedicacionRepository.buscar_por_id(id)
    
    @staticmethod
    def buscar_todos():
        return TipoDedicacionRepository.buscar_todos()
    
    @staticmethod
    def actualizar(id: int, tipo_dedicacion: TipoDedicacion):
        return TipoDedicacionRepository.actualizar(id, tipo_dedicacion)
    
    @staticmethod
    def borrar_por_id(id: int):
        return TipoDedicacionRepository.borrar_por_id(id)