from flask import jsonify, Blueprint, request
from app.mapping.autoridad_mapping import AutoridadMapping
from app.services.autoridad_service import AutoridadService

autoridad_bp = Blueprint('autoridad', __name__)

@autoridad_bp.route('/autoridad', methods=['GET'])
def buscar_todas():
    autoridades = AutoridadService.buscar_todas()
    return jsonify([AutoridadMapping.to_dict(a) for a in autoridades]), 200

@autoridad_bp.route('/autoridad/<int:id>', methods=['GET'])
def buscar_por_id(id):
    autoridad = AutoridadService.buscar_por_id(id)
    if autoridad is None:
        return jsonify({"error": "Autoridad no encontrada"}), 404
    return jsonify(AutoridadMapping.to_dict(autoridad)), 200

@autoridad_bp.route('/autoridad', methods=['POST'])
def crear():
    data = request.get_json()
    nueva_autoridad = AutoridadService.crear(data)
    return jsonify(AutoridadMapping.to_dict(nueva_autoridad)), 201

@autoridad_bp.route('/autoridad/<int:id>', methods=['DELETE'])
def borrar_por_id(id):
    ok = AutoridadService.borrar_por_id(id)
    if not ok:
        return jsonify({"error": "Autoridad no encontrada"}), 404
    return jsonify({"mensaje": "Autoridad borrada exitosamente"}), 200