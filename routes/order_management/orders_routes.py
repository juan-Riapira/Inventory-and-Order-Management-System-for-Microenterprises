from services.order_management.orders_service import (
    list_orders,
    register_order,
    update_order,
    delete_order
)
from flask import Blueprint, jsonify, request
from auth.keycloak_config import token_required

orders_bp = Blueprint('orders_bp', __name__)

@orders_bp.get('/')
#@token_required    
def get_orders():
    orders = list_orders()
    return jsonify([{
        "id": o.id,
        "customer_name": o.customer_name,
        "customer_phone": o.customer_phone,
        "status": o.status,
        "delivery_date": o.delivery_date,
        "items": len(o.items)
    } for o in orders])

@orders_bp.post('/')
#@token_required        
def create_order():
    data = request.get_json()
    new_order = register_order(data)
    return jsonify({"message": "Order registered", "id": new_order.id}), 201

@orders_bp.put('/<int:id>')
@token_required
def update_order(id):
    data = request.get_json()
    updated_order = update_order(id, data)
    if updated_order:
        return jsonify({"message": "Order updated", "id": updated_order.id}), 200
    return jsonify({"message": "Order not found"}), 404

@orders_bp.delete('/<int:id>')
@token_required
def delete_order(id):
    deleted_order = delete_order(id)
    if deleted_order:
        return jsonify({"message": "Order deleted", "id": deleted_order.id}), 200
    return jsonify({"message": "Order not found"}), 404

@orders_bp.get('/<int:id>')
#@token_required
def get_order_by_id(id):
    order = list_orders().filter_by(id=id).first()
    if order:
        return jsonify({
            "id": order.id,
            "customer_name": order.customer_name,
            "customer_phone": order.customer_phone,
            "status": order.status,
            "delivery_date": order.delivery_date,
            "items": len(order.items)
        }), 200
    return jsonify({"message": "Order not found"}), 404