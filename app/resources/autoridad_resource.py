from flask import jsonify, Blueprint, request
from app.mapping.autoridad_schema import AutoridadSchema
from app.models.autoridad import Autoridad
from app.services.autoridad_service import AutoridadService
from app import db

autoridad_bp = Blueprint('autoridad', __name__)
autoridad_schema = AutoridadSchema()
autoridades_schema = AutoridadSchema(many=True)

@autoridad_bp.route('/autoridad', methods=['GET'])
def buscar_todas():
    autoridades = AutoridadService.buscar_todas()
    return jsonify(autoridades_schema.dump(autoridades)), 200

@autoridad_bp.route('/autoridad/<int:id>', methods=['GET'])
def buscar_por_id(id):
    autoridad = AutoridadService.buscar_por_id(id)
    if autoridad is None:
        return jsonify({"error": "Autoridad no encontrada"}), 404
    return jsonify(autoridad_schema.dump(autoridad)), 200

@autoridad_bp.route('/autoridad', methods=['POST'])
def crear():
    data = request.get_json()
    try:
        autoridad = autoridad_schema.load(data)
    except Exception as e:
        return jsonify({'error': str(e)}), 400
    db.session.add(autoridad)
    db.session.commit()
    return jsonify(autoridad_schema.dump(autoridad)), 201

@autoridad_bp.route('/autoridad/<int:id>', methods=['DELETE'])
def borrar_por_id(id):
    autoridad = AutoridadService.buscar_por_id(id)
    if not autoridad:
        return jsonify({"error": "Autoridad no encontrada"}), 404
    db.session.delete(autoridad)
    db.session.commit()
    return jsonify({"mensaje": "Autoridad borrada exitosamente"}), 200