from app.models import Orientacion
from app.repositories.orientacion_repositorio import OrientacionRepository

class OrientacionService:
  @staticmethod
  def crear(orientacion: Orientacion):
    OrientacionRepository.crear(orientacion)
    return orientacion

  @staticmethod
  def buscar_por_id(id: int):
    orientacion = OrientacionRepository.buscar_por_id(id)
    return orientacion
  
  @staticmethod
  def buscar_todas():
    orientaciones = OrientacionRepository.buscar_todas()
    return orientaciones
    
  @staticmethod
  def actualizar(orientacion: Orientacion, id: int):
    OrientacionRepository.actualizar(orientacion, id)
    return orientacion
  
  @staticmethod
  def borrar_por_id(id: int):
    orientacion = OrientacionRepository.borrar_por_id(id)