from app.models.categoria_cargo import CategoriaCargo
from app import db

class CategoriaCargoService:
    @staticmethod
    def buscar_todos():
        return CategoriaCargo.query.all()

    @staticmethod
    def buscar_por_id(id_categoria):
        return CategoriaCargo.query.get(id_categoria)

    @staticmethod
    def crear(data):
        nueva_categoria = CategoriaCargo(**data)
        db.session.add(nueva_categoria)
        db.session.commit()
        return nueva_categoria

    @staticmethod
    def borrar_por_id(id_categoria):
        categoria = CategoriaCargo.query.get(id_categoria)
        if categoria:
            db.session.delete(categoria)
            db.session.commit()
            return True
        return False
