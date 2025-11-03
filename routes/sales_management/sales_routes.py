from services.sales_management.sales_service import (
    list_sales,
    register_sale,
    update_sale,
    delete_sale,
    get_sale_by_id
)
from flask import Blueprint, jsonify, request
from auth.keycloak_config import token_required

sales_bp = Blueprint('sales', __name__)

@sales_bp.get('/')
#@token_required
def get_sales():
    sales = list_sales()
    return jsonify([{
        "id": item.id,
        "sale_id": item.sale_id,
        "product_id": item.product_id,
        "quantity": item.quantity,
        "unit_price": item.unit_price,
        "subtotal": item.subtotal
    } for item in sales])
    
    
@sales_bp.post('/')
#@token_required
def create_sale():
    data = request.json
    new_sale = register_sale(data)
    return jsonify({"message": "Sale created successfully", "id": new_sale.id}), 201

@sales_bp.put('/<int:id>')
@token_required
def update_sale(id):
    data = request.json
    updated_sale = update_sale(id, data)
    if updated_sale:
        return jsonify({"message": "Sale updated successfully"}), 200
    return jsonify({"message": "Sale not found"}), 404

@sales_bp.delete('/<int:id>')
@token_required
def delete_sale(id):
    if delete_sale(id):
        return jsonify({"message": "Sale deleted successfully"}), 200
    return jsonify({"message": "Sale not found"}), 404