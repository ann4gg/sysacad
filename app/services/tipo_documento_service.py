from app.models.tipo_documento import TipoDocumento
from app import db

class TipoDocumentoService:
    @staticmethod
    def create_tipo_documento(nombre, descripcion):
        nuevo_tipo_documento = TipoDocumento(nombre=nombre, descripcion=descripcion)
        db.session.add(nuevo_tipo_documento)
        db.session.commit()
        return nuevo_tipo_documento

    @staticmethod
    def get_tipo_documento(tipo_documento_id):
        return TipoDocumento.query.get(tipo_documento_id)

    @staticmethod
    def update_tipo_documento(tipo_documento_id, nombre, descripcion):
        tipo_documento = TipoDocumento.query.get(tipo_documento_id)
        if tipo_documento:
            tipo_documento.nombre = nombre
            tipo_documento.descripcion = descripcion
            db.session.commit()
        return tipo_documento

    @staticmethod
    def delete_tipo_documento(tipo_documento_id):
        tipo_documento = TipoDocumento.query.get(tipo_documento_id)
        if tipo_documento:
            db.session.delete(tipo_documento)
            db.session.commit()
        return tipo_documento