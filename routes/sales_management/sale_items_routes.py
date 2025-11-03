from services.sales_management.sale_items_service import (
    list_sale_items,
    register_sale_item,
    update_sale_item,
    delete_sale_item
)
from flask import Blueprint, jsonify, request
from auth.keycloak_config import token_required

sale_items_bp = Blueprint('sale_items', __name__)

@sale_items_bp.get('/')
#@token_required     
def get_sale_items():
    items = list_sale_items()
    return jsonify([{
        "id": item.id,
        "sale_id": item.sale_id,
        "product_id": item.product_id,
        "quantity": item.quantity,
        "unit_price": item.unit_price,
        "subtotal": item.subtotal
    } for item in items])

@sale_items_bp.post('/')
#@token_required
def create_sale_item():
    data = request.get_json()
    new_item = register_sale_item(data)
    return jsonify({"message": "Sale item registered", "id": new_item.id}), 201

@sale_items_bp.put('/<int:id>')
@token_required         
def update_sale_item(id):
    data = request.get_json()
    item = update_sale_item(id, data)
    if item:
        return jsonify({"message": "Sale item updated", "id": item.id}), 200
    return jsonify({"message": "Sale item not found"}), 404

@sale_items_bp.delete('/<int:id>')
@token_required 
def delete_sale_item(id):
    item = delete_sale_item(id)
    if item:
        return jsonify({"message": "Sale item deleted", "id": item.id}), 200
    return jsonify({"message": "Sale item not found"}), 404