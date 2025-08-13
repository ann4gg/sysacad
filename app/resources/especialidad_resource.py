from flask import Blueprint, jsonify, request
from app.mapping.especialidad_mapping import EspecialidadMapping
from app.services.especialidad_service import EspecialidadService

especialidad_bp = Blueprint('especialidad', __name__)

@especialidad_bp.route('/especialidad', methods=['GET'])
def buscar_todas():
    especialidades = EspecialidadService.buscar_todas()
    return jsonify([EspecialidadMapping.to_dict(e) for e in especialidades]), 200

@especialidad_bp.route('/especialidad/<string:nombre>/<string:letra>', methods=['GET'])
def buscar_por_clave(nombre, letra):
    especialidad = EspecialidadService.buscar_por_clave(nombre, letra)
    if especialidad is None:
        return jsonify({"error": "Especialidad no encontrada"}), 404
    return jsonify(EspecialidadMapping.to_dict(especialidad)), 200

@especialidad_bp.route('/especialidad', methods=['POST'])
def crear():
    data = request.get_json()
    nueva_especialidad = EspecialidadService.crear(data)
    return jsonify(EspecialidadMapping.to_dict(nueva_especialidad)), 201

@especialidad_bp.route('/especialidad/<string:nombre>/<string:letra>', methods=['DELETE'])
def borrar_por_clave(nombre, letra):
    ok = EspecialidadService.borrar_por_clave(nombre, letra)
    if not ok:
        return jsonify({"error": "Especialidad no encontrada"}), 404
    return jsonify({"mensaje": "Especialidad borrada exitosamente"}), 200