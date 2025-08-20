from app.models import Grado
from app.repositories.grado_repositorio import GradoRepository

class GradoService:
  @staticmethod
  def crear(grado: Grado):
    GradoRepository.crear(grado)
    return grado

  def buscar_por_id(id: int):
    grado = GradoRepository.buscar_por_id(id)
    return grado
    
  def buscar_todos():
    grados = GradoRepository.buscar_todos()
    return grados

  def actualizar(grado: Grado, id: int):
    GradoRepository.actualizar(grado, id)
    return grado
  
  def borrar_por_id(id: int):
    grado = GradoRepository.borrar_por_id(id)