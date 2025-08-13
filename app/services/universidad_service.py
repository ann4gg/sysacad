from app.models import Universidad
from app import db
#from app.repositories import UniversidadRepository

""""
debo pasar las instancias a repositories para el service solo se encarga
de la lógica de negocio y delega el acceso a datos al repository 
""""

class UniversidadService:
    @staticmethod
    def buscar_todas():
        return Universidad.query.all()
    #return UniversidadRepository.buscar_todas()

    @staticmethod
    def buscar_por_id(id):
        return Universidad.query.get(id)
    #return UniversidadRepository.buscar_por_id(id)

    @staticmethod
    def crear(data):
        universidad = Universidad(**data)
        db.session.add(universidad)
        db.session.commit()
        return universidad
    #return UniversidadRepository.crear_universidad(universidad)

    @staticmethod
    def borrar_por_id(id):
        """
        Borra una universidad por su ID.
        :param id: ID de la universidad a borrar.
        :return: True si se borró correctamente, False si no se encontró.

        universidad = UniversidadRepository.buscar_por_id(id)
        if not universidad:
            return None
        return universidad

        """
        universidad = Universidad.query.get(id)
        if not universidad:
            return False
        db.session.delete(universidad)
        db.session.commit()
        return True
    
    
    """
    @staticmethod
    def actualizar_universidad(data, id):
        universidad_existente = UniversidadRepository.buscar_por_id(id)
        if not universidad_existente:
            return None
        universidad_existente.nombre = universidad.nombre
        universidad_existente.sigla = universidad.sigla
        return universidad_existente
    """