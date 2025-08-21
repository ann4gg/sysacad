from flask import jsonify, Blueprint

home_bp = Blueprint('home', __name__)

@home.route('/', methods=['GET'])
def index():
    resp = jsonify('OK')
    resp.status_code = 200
    return resp