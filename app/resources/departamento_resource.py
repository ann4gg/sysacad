from flask import jsonify, Blueprint, request
from app.mapping.departamento_mapping import DepartamentoMapping
from app.services.departamento_service import DepartamentoService

departamento_bp = Blueprint('departamento', __name__)

@departamento_bp.route('/departamento', methods=['GET'])
def buscar_todos():
    departamentos = DepartamentoService.buscar_todos()
    return jsonify([DepartamentoMapping.to_dict(d) for d in departamentos]), 200

@departamento_bp.route('/departamento/<int:id>', methods=['GET'])
def buscar_por_id(id):
    departamento = DepartamentoService.buscar_por_id(id)
    if departamento is None:
        return jsonify({"error": "Departamento no encontrado"}), 404
    return jsonify(DepartamentoMapping.to_dict(departamento)), 200

@departamento_bp.route('/departamento', methods=['POST'])
def crear():
    data = request.get_json()
    nuevo_departamento = DepartamentoService.crear(data)
    return jsonify(DepartamentoMapping.to_dict(nuevo_departamento)), 201

@departamento_bp.route('/departamento/<int:id>', methods=['DELETE'])
def borrar_por_id(id):
    ok = DepartamentoService.borrar_por_id(id)
    if not ok:
        return jsonify({"error": "Departamento no encontrado"}), 404
    return jsonify({"mensaje": "Departamento borrado exitosamente"}), 200