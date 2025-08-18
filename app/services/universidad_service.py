from flask import current_app
from app.models.universidad import Universidad
from app.repositories.universidad_repositorio import UniversidadRepository
from app.services.hashid_service import HashidService

# Se crea cuando se necesite usando config
def get_hashid_service():
    return HashidService(
        salt=current_app.config['HASHIDS_SALT'],
        min_length=current_app.config['HASHIDS_MIN_LENGTH'],
        alphabet=current_app.config['HASHIDS_ALPHABET']
    )

universidad_repository = UniversidadRepository()


class UniversidadService:

    def crear(self, data):
        universidad = Universidad(**data)
        universidad_repository.guardar(universidad)
        hashid_service = get_hashid_service()
        universidad.hashid = hashid_service.encode(universidad.id)
        return universidad

    def buscar_por_id(self, id):
        universidad = universidad_repository.buscar_por_id(id)
        if universidad:
            hashid_service = get_hashid_service()
            universidad.hashid = hashid_service.encode(universidad.id)
        return universidad

    def buscar_todas(self):
        universidades = universidad_repository.buscar_todas()
        hashid_service = get_hashid_service()
        for uni in universidades:
            uni.hashid = hashid_service.encode(uni.id)
        return universidades

    def actualizar(self, id, data):
        universidad = universidad_repository.buscar_por_id(id)
        if not universidad:
            return None
        for key, value in data.items():
            setattr(universidad, key, value)
        universidad_repository.guardar(universidad)
        hashid_service = get_hashid_service()
        universidad.hashid = hashid_service.encode(universidad.id)
        return universidad

    def eliminar(self, id):
        universidad = universidad_repository.buscar_por_id(id)
        if universidad:
            universidad_repository.eliminar(universidad)
            return True
        return False
