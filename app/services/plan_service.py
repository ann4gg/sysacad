from app.models import Plan
from app.repositories.plan_repositorio import PlanRepository
class PlanService:
  
  @staticmethod
  def crear(plan : Plan) -> Plan:
    return PlanRepository.crear(plan)
  
  @staticmethod
  def buscar_por_id(id: int) -> Plan | None:
    return PlanRepository.buscar_por_id(id)

  @staticmethod
  def buscar_todos() -> list[Plan]:
    return PlanRepository.buscar_todos()
  
  @staticmethod
  def actualizar_plan(id: int, plan: Plan) -> Plan | None:
    plan_existente = PlanRepository.buscar_por_id(id)
    if not plan_existente:
      return None
    # agregar Actualizar los campos del plan existente con los valores del nuevo plan
  
  @staticmethod
  def borrar_por_id(id: int):
    return PlanRepository.borrar_por_id(id)