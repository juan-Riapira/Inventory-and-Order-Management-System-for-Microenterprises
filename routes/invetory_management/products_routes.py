from flask import Blueprint, jsonify, request
from auth.keycloak_config import token_required
from services.inventory_management.products_service import (
    get_products as get_products_service,
    create_product as create_product_service,
    update_product as update_product_service,
    delete_product as delete_product_service,
    get_low_stock_alerts as get_low_stock_alerts_service,
    get_product_by_id as get_product_by_id_service

)

inventory_bp = Blueprint('inventory', __name__)

@inventory_bp.get('/')
#@token_required
def get_products():
    products = get_products_service()
    return jsonify([{
        "id": p.id,
        "code": p.code,
        "name": p.name,
        "price": p.price,
        "quantity": p.quantity
    } for p in products])

@inventory_bp.post('/')
#@token_required
def create_product():
    data = request.json
    new_product = create_product_service(data)
    return jsonify({"message": "Product registered", "id": new_product.id}), 201

@inventory_bp.put('/<int:id>')
#@token_required
def update_product(id):
    data = request.json
    product = update_product_service(id, data)
    if not product:
        return jsonify({"error": "Product not found"}), 404
    return jsonify({"message": "Product updated"})

@inventory_bp.delete('/<int:id>')
@token_required
def delete_product(id):
    product = delete_product_service(id)
    if not product:
        return jsonify({"error": "Product not found"}), 404
    return jsonify({"message": "Product deleted"})

@inventory_bp.get('/alertas')
@token_required
def get_alerts():
    products = get_low_stock_alerts_service()
    return jsonify([{
        "name": p.name,
        "quantity": p.quantity,
        "minimum_stock": p.minimum_stock
    } for p in products])

@inventory_bp.get('/<int:id>')
@token_required
def get_product_by_id(id):
    product = get_product_by_id_service(id)
    if product:
        return jsonify({
            "id": product.id,
            "code": product.code,
            "name": product.name,
            "price": product.price,
            "quantity": product.quantity
        })
    return jsonify({"error": "Product not found"}), 404