from flask import Blueprint, jsonify, request
from dataclasses import asdict
def create_routes(catalog, orders):
    api = Blueprint('api', __name__, url_prefix='/api')
    @api.get('/health')
    def health(): return jsonify(status='ok')
    @api.get('/products')
    def products(): return jsonify([asdict(p) for p in catalog.list()])
    @api.post('/orders')
    def create_order():
        try: return jsonify(orders.create(request.get_json(silent=True))), 201
        except ValueError as error: return jsonify(error=str(error)), 400
    return api
