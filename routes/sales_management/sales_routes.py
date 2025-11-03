from services.sales_management.sales_service import (
    get_sales as get_sales_service,
    create_sale as create_sale_service,
    update_sale as update_sale_service,
    delete_sale as delete_sale_service,
    get_sale_by_id as get_sale_by_id_service
)
from flask import Blueprint, jsonify, request
from auth.keycloak_config import token_required

sales_bp = Blueprint('sales', __name__)

@sales_bp.get('/')
#@token_required
def get_sales():
    sales = get_sales_service()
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
    new_sale = create_sale_service(data)
    return jsonify({"message": "Sale created successfully", "id": new_sale.id}), 201

@sales_bp.put('/<int:id>')
@token_required
def update_sale(id):
    data = request.json
    updated_sale = update_sale_service(id, data)
    if updated_sale:
        return jsonify({"message": "Sale updated successfully"}), 200
    return jsonify({"message": "Sale not found"}), 404

@sales_bp.delete('/<int:id>')
@token_required
def delete_sale(id):
    if delete_sale_service(id):
        return jsonify({"message": "Sale deleted successfully"}), 200
    return jsonify({"message": "Sale not found"}), 404

@sales_bp.get('/<int:id>')
@token_required     
def get_sale_by_id(id):
    sale = get_sale_by_id_service(id)
    if sale:
        return jsonify({
            "id": sale.id,
            "customer_name": sale.customer_name,
            "customer_email": sale.customer_email,
            "sale_date": sale.sale_date,
            "total_amount": sale.total_amount
        }), 200
    return jsonify({"message": "Sale not found"}), 404