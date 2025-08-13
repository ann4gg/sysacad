from app.models.tipo_dedicacion import TipoDedicacion
from app import db

class TipoDedicacionService:
    @staticmethod
    def buscar_todas():
        return TipoDedicacion.query.all()

    @staticmethod
    def buscar_por_id(id):
        return TipoDedicacion.query.get(id)

    @staticmethod
    def crear(data):
        tipo_dedicacion = TipoDedicacion(**data)
        db.session.add(tipo_dedicacion)
        db.session.commit()
        return tipo_dedicacion

    @staticmethod
    def borrar_por_id(id):
        tipo_dedicacion = TipoDedicacion.query.get(id)
        if not tipo_dedicacion:
            return False
        db.session.delete(tipo_dedicacion)
        db.session.commit()
        return True