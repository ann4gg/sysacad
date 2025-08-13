from flask import jsonify, Blueprint, request
from marshmallow import ValidationError


from app.mapping.universidad_mapping import UniversidadMapping
from app.services.universidad_service import UniversidadService

universidad_bp = Blueprint('universidad', __name__)
universidad_mapping = UniversidadMapping()

@universidad_bp.route('/universidad', methods=['GET'])
def buscar_todos():
    universidades = UniversidadService.buscar_todos()
    return universidad_mapping.dump(universidades, many=True), 200
    
@universidad_bp.route('/universidad/<int:id>', methods=['GET'])
def buscar_por_id(id):
    universidad = UniversidadService.buscar_por_id(id)
    if universidad is None:
        return jsonify({"error": "Universidad no encontrada"}), 404
    return universidad_mapping.dump(universidad), 200

@universidad_bp.route('/universidad', methods=['POST'])
def crear():
    try:
        universidad = universidad_mapping.load(request.get_json())
    except ValidationError as err:
        return jsonify(err.messages), 400
    UniversidadService.crear(universidad) 
    return jsonify({"mensaje": "Universidad creada exitosamente"}), 201


@universidad_bp.route('/universidad/<int:id>', methods=['DELETE'])
def borrar_por_id(id):
    eliminado = UniversidadService.borrar_por_id(id)
    if not eliminado:
        return jsonify({"error": "Universidad no encontrada"}), 404
    return jsonify({"mensaje": "Universidad borrada exitosamente"}), 200