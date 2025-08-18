from app.models.autoridad import Autoridad
from app import db, cache
from app.repositories.autoridad_repositorio import AutoridadRepository

class AutoridadService:
    @staticmethod
    @cache.cached(timeout=60, key_prefix="todas_autoridades")
    def buscar_todas():
        return AutoridadRepository.buscar_todas()

    @staticmethod
    def buscar_por_id(id):
        return AutoridadRepository.buscar_por_id(id)

    @staticmethod
    def crear(data):
        # Permite recibir un dict o un objeto Autoridad
        if isinstance(data, Autoridad):
            autoridad = data
        else:
            autoridad = Autoridad(**data)
        db.session.add(autoridad)
        db.session.commit()
        
        # invalidar cache cuando se crea algo nuevo
        cache.delete("todas_autoridades")
        cache.delete_memoized(AutoridadService.buscar_por_id, autoridad.id)
        
        
        return autoridad

    @staticmethod
    def borrar_por_id(id):
        autoridad = Autoridad.query.get(id)
        if not autoridad:
            return False
        db.session.delete(autoridad)
        db.session.commit()
        
        # invalidar cache cuando se borra
        cache.delete("todas_autoridades")
        cache.delete_memoized(AutoridadService.buscar_por_id, id)
        
        
        return True
