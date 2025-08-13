from app.models.departamento import Departamento
from app import db

class DepartamentoService:
    @staticmethod
    def buscar_todas():
        return Departamento.query.all()

    @staticmethod
    def buscar_por_id(id):
        return Departamento.query.get(id)

    @staticmethod
    def crear(data):
        departamento = Departamento(**data)
        db.session.add(departamento)
        db.session.commit()
        return departamento

    @staticmethod
    def borrar_por_id(id):
        departamento = Departamento.query.get(id)
        if not departamento:
            return False
        db.session.delete(departamento)
        db.session.commit()
        return True