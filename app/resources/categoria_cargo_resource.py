from flask import jsonify, Blueprint, request
from app.models.facultad import Facultad
from app.services.facultad_service import FacultadService

categoria_cargo_bp = Blueprint('categoria_cargo', __name__)

@categoria_cargo_bp.route('/categoria_cargo', methods=['GET'])
def buscar_todos():
    categorias = FacultadService.buscar_todos()
    return jsonify([FacultadMapping.to_dict(c) for c in categorias]), 200

@categoria_cargo_bp.route('/categoria_cargo/<int:id>', methods=['GET'])
def buscar_por_id(id):
    categoria = FacultadService.buscar_por_id(id)
    if categoria is None:
        return jsonify({"error": "Categoría no encontrada"}), 404
    return jsonify(FacultadMapping.to_dict(categoria)), 200

@categoria_cargo_bp.route('/categoria_cargo', methods=['POST'])
def crear():
    data = request.get_json()
    nueva_categoria = FacultadService.crear(data)
    return jsonify(FacultadMapping.to_dict(nueva_categoria)), 201

@categoria_cargo_bp.route('/categoria_cargo/<int:id>', methods=['DELETE'])
def borrar_por_id(id):
    ok = FacultadService.borrar_por_id(id)
    if not ok:
        return jsonify({"error": "Categoría no encontrada"}), 404
    return jsonify({"mensaje": "Categoría borrada exitosamente"}), 200