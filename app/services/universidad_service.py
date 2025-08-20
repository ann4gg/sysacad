from app.models import Universidad
from app.repositories.universidad_repositorio import UniversidadRepository
class UniversidadService:

  @staticmethod
  def crear_universidad(universidad: Universidad):
    UniversidadRepository.crear_universidad(universidad)
    return universidad

  def buscar_todos():
    universidades = UniversidadRepository.buscar_todos()
    return universidades

  def buscar_por_id(id: int):
    universidad = UniversidadRepository.buscar_por_id(id)
    return universidad
    
  def actualizar_universidad(universidad: Universidad, id: int):
    UniversidadRepository.actualizar(universidad, id)
    return universidad
  
  def borrar_universidad(id: int):
    universidad= UniversidadRepository.borrar_universidad(id)
    return universidad