from services.order_management.orders_item_service import (
    list_order_items,
    create_order_item,
    update_order_item,
    delete_order_item
)

from flask import Blueprint, jsonify, request
from auth.keycloak_config import token_required



orders_item_bp = Blueprint('orders_item', __name__)
@orders_item_bp.get('/')
#@token_required
def get_orders_items():
    orders_items = list_order_items()
    return jsonify([{
        "id": item.id,
        "order_id": item.order_id,
        "product_id": item.product_id,
        "quantity": item.quantity,
        "unit_price": item.unit_price,
        "subtotal": item.subtotal
    } for item in orders_items])

@orders_item_bp.post('/')
#@token_required
def create_order_item():
    data = request.get_json()
    new_order_item = create_order_item(data)
    return jsonify({"message": "Order item registered", "id": new_order_item.id}), 201

@orders_item_bp.put('/<int:id>')
@token_required
def update_order_item(id):
    data = request.get_json()
    updated_order_item = update_order_item(id, data)
    if not updated_order_item:
        return jsonify({"message": "Order item not found"}), 404
    return jsonify({"message": "Order item updated", "id": updated_order_item.id}), 200

@orders_item_bp.delete('/<int:id>')
@token_required
def delete_order_item(id):
    deleted_order_item = delete_order_item(id)
    if not deleted_order_item:
        return jsonify({"message": "Order item not found"}), 404
    return jsonify({"message": "Order item deleted"}), 204

@orders_item_bp.get('/<int:id>')
#@token_required
def get_order_by_id(id):
    order_item = list_order_items().filter_by(id=id).first()
    if order_item:
        return jsonify({
            "id": order_item.id,
            "order_id": order_item.order_id,
            "product_id": order_item.product_id,
            "quantity": order_item.quantity,
            "unit_price": order_item.unit_price,
            "subtotal": order_item.subtotal
        })
    return jsonify({"message": "Order item not found"}), 404