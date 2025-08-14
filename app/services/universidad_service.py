from app.models import Universidad
from app import db
from app.repositories.universidad_repositorio import UniversidadRepository

""""
debo pasar las instancias a repositories para el service solo se encarga
de la lógica de negocio y delega el acceso a datos al repository 
""""

class UniversidadService:
    @staticmethod
    def buscar_todas():
        return UniversidadRepository.buscar_todas()

    @staticmethod
    def buscar_por_id(id):
        return UniversidadRepository.buscar_por_id(id)

    @staticmethod
    def crear(data):
        universidad = Universidad(**data)
        db.session.add(universidad)
        db.session.commit()
        return UniversidadRepository.crear_universidad(universidad)

    @staticmethod
    def borrar_por_id(id: int) -> bool:
        """
        Borra una universidad por su ID.
        :param id: ID de la universidad a borrar.
        :return: True si se borró correctamente, False si no se encontró.

        universidad = UniversidadRepository.buscar_por_id(id)
        if not universidad:
            return None
        return universidad

        """
        universidad = UniversidadRepository.buscar_por_id(id)
        if not universidad:
            return None
        return universidad
    
    
    @staticmethod
    def actualizar_universidad(universidad: Universidad, id: int):
        UniversidadRepository.actualizar_universidad(Universidad, id)
        return Universidad