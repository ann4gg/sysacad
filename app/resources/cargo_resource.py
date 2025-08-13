from flask import jsonify, Blueprint, request
from app.mapping.cargo_mapping import CargoMapping
from app.services.cargo_service import CargoService

cargo_bp = Blueprint('cargo', __name__)

@cargo_bp.route('/cargo', methods=['GET'])
def buscar_todos():
    cargos = CargoService.buscar_todos()
    return jsonify([CargoMapping.to_dict(c) for c in cargos]), 200

@cargo_bp.route('/cargo/<string:nombre>', methods=['GET'])
def buscar_por_nombre(nombre):
    cargo = CargoService.buscar_por_nombre(nombre)
    if cargo is None:
        return jsonify({"error": "Cargo no encontrado"}), 404
    return jsonify(CargoMapping.to_dict(cargo)), 200

@cargo_bp.route('/cargo', methods=['POST'])
def crear():
    data = request.get_json()
    nuevo_cargo = CargoService.crear(data)
    return jsonify(CargoMapping.to_dict(nuevo_cargo)), 201

@cargo_bp.route('/cargo/<string:nombre>', methods=['DELETE'])
def borrar_por_nombre(nombre):
    ok = CargoService.borrar_por_nombre(nombre)
    if not ok:
        return jsonify({"error": "Cargo no encontrado"}), 404
    return jsonify({"mensaje": "Cargo borrado exitosamente"}), 200