from services.sales_management.payment_methods_service import (
    list_payment_methods,
    register_payment_method,
    update_payment_method,
    delete_payment_method
)
from flask import Blueprint, jsonify, request
from auth.keycloak_config import token_required

payment_methods_bp = Blueprint('payment_methods', __name__)

@payment_methods_bp.get('/')    
#@token_required
def get_payment_methods():
    methods = list_payment_methods()
    return jsonify([{
        "id": method.id,
        "name": method.name,
        "description": method.description
    } for method in methods])

@payment_methods_bp.post('/')
#@token_required 
def create_payment_method():
    data = request.get_json()
    new_method = register_payment_method(data)
    return jsonify({"message": "Payment method registered", "id": new_method.id}), 201

@payment_methods_bp.put('/<int:id>')
@token_required
def update_payment_method(id):
    data = request.get_json()
    updated_method = update_payment_method(id, data)
    if not updated_method:
        return jsonify({"message": "Payment method not found"}), 404
    return jsonify({"message": "Payment method updated", "id": updated_method.id}), 200

@payment_methods_bp.delete('/<int:id>')
@token_required 
def delete_payment_method(id):
    deleted_method = delete_payment_method(id)
    if not deleted_method:
        return jsonify({"message": "Payment method not found"}), 404
    return jsonify({"message": "Payment method deleted", "id": deleted_method.id}), 200