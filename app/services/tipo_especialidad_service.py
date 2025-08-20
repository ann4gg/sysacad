from app.models import TipoEspecialidad
from app.repositories.tipo_especialidad_repositorio import TipoEspecialidadRepository

class TipoEspecialidadService:

    @staticmethod
    def crear_tipoespecialidad(tipoespecialidad: TipoEspecialidad):
        TipoEspecialidadRepository.crear(tipoespecialidad)
        return tipoespecialidad
    
    def buscar__por_id(id: int):
        tipoespecialidad = TipoEspecialidadRepository.buscar_por_id(id)
        return tipoespecialidad
    
    def actualizar_tipoespecialidad(tipoespecialidad: TipoEspecialidad, id: int):
        TipoEspecialidadRepository.actualizar(tipoespecialidad, id)
        return tipoespecialidad
    
    def borrar_por_id(id: int):
        tipoespecialidad = TipoEspecialidadRepository.borrar_por_id(id)