from flask import jsonify, Blueprint, request
from app.mapping.facultad_mapping import FacultadMapping
from app.services.facultad_service import FacultadService

facultad_bp = Blueprint('facultad', __name__)

@facultad_bp.route('/facultad', methods=['GET'])
def buscar_todas():
    facultades = FacultadService.buscar_todas()
    return jsonify([FacultadMapping.to_dict(f) for f in facultades]), 200

@facultad_bp.route('/facultad/<int:id>', methods=['GET'])
def buscar_por_id(id):
    facultad = FacultadService.buscar_por_id(id)
    if facultad is None:
        return jsonify({"error": "Facultad no encontrada"}), 404
    return jsonify(FacultadMapping.to_dict(facultad)), 200

@facultad_bp.route('/facultad', methods=['POST'])
def crear():
    data = request.get_json()
    nueva_facultad = FacultadService.crear(data)
    return jsonify(FacultadMapping.to_dict(nueva_facultad)), 201

@facultad_bp.route('/facultad/<int:id>', methods=['DELETE'])
def borrar_por_id(id):
    ok = FacultadService.borrar_por_id(id)
    if not ok:
        return jsonify({"error": "Facultad no encontrada"}), 404
    return jsonify({"mensaje": "Facultad borrada exitosamente"}), 200