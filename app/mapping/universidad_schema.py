from marshmallow import Schema, fields
from app.models.universidad import Universidad


class UniversidadMapping(Schema):
    id = fields.Int()
    nombre = fields.Str()
    direccion = fields.Str()
    ciudad = fields.Str()
    provincia = fields.Str()
    pais = fields.Str()
    telefono = fields.Str()
    email = fields.Str()