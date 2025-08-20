from app.models import Facultad
from app.repositories.facultad_repositorio import FacultadRepository
class FacultadService:

  @staticmethod
  def crear(facultad: Facultad):
    FacultadRepository.crear(facultad)
    return facultad

  def buscar_por_id(id: int):
    facultad = FacultadRepository.buscar_por_id(id)
    return facultad
  
  def buscar_todos():
    facultades = FacultadRepository.buscar_todos()
    return facultades
    
  def actualizar(facultad: Facultad, id: int):
    FacultadRepository.actualizar(facultad, id)
    return facultad
  
  def borrar_por_id(id: int):
    facultad = FacultadRepository.borrar_por_id(id)