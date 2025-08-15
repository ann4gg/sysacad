from app.models import Universidad
from app import db
from app.repositories.universidad_repositorio import UniversidadRepository
from app.services.hashid_service import HashidService

hash_service = HashidService()


"""
debo pasar las instancias a repositories para el service solo se encarga
de la lógica de negocio y delega el acceso a datos al repository 
"""

class UniversidadService:
    @staticmethod
    def buscar_todas():
        universidades = UniversidadRepository.buscar_todas()
        for uni in universidades:
            uni.hashid = hash_service.encode(uni.id)
        return universidades

    @staticmethod
    def buscar_por_id(id):
        real_id = hash_service.decode_id(id)
        universidad = UniversidadRepository.buscar_por_id(real_id)
        if universidad:
            universidad.id = hash_service.encode_id(universidad.id)
        return universidad

    @staticmethod
    def crear(data):
        universidad = Universidad(**data)
        db.session.add(universidad)
        db.session.commit()
        universidad.id = hash_service.encode_id(universidad.id)
        return universidad

    @staticmethod
    def borrar_por_id(hash_id: str) -> bool:
        real_id = hash_service.decode_id(hash_id)
        universidad = UniversidadRepository.buscar_por_id(real_id)
        if not universidad:
            return False
        db.session.delete(universidad)
        db.session.commit()
        return True
    
    @staticmethod
    def actualizar_universidad(data, hash_id: str):
        real_id = hash_service.decode_id(hash_id)
        return UniversidadRepository.actualizar_universidad(data, real_id)