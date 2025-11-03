from flask import Blueprint
from flask import jsonify, request
from auth.keycloak_config import token_required
from services.inventory_management.supliers_service import (
    get_suppliers as get_suppliers_service,
    create_supplier as create_supplier_service,
    update_supplier as update_supplier_service,
    delete_supplier as delete_supplier_service,
    get_supplier_by_id as get_supplier_by_id_service
)

suppliers_bp = Blueprint('suppliers', __name__)

@suppliers_bp.route('/', methods=['GET'])
#@token_required
def get_suppliers():
    suppliers = get_suppliers_service()
    return jsonify(
        [{  
            "id": s.id,
            "name": s.name,
            "contact": s.contact,
            "phone": s.phone,
            "email": s.email
        } for s in suppliers]
    )


@suppliers_bp.route('/', methods=['POST'])
@token_required
def create_supplier():
    data = request.json
    new_supplier = create_supplier_service(data)
    return jsonify({"message": "Supplier registered", "id": new_supplier.id}), 201

@suppliers_bp.route('/<int:id>', methods=['PUT'])
@token_required
def update_supplier(id):
    data = request.json
    updated_supplier = update_supplier_service(id, data)
    if updated_supplier:
        return jsonify({"message": "Supplier updated", "id": updated_supplier.id}), 200
    return jsonify({'error': 'Supplier not found'}), 404

@suppliers_bp.route('/<int:id>', methods=['DELETE'])
#@token_required
def delete_supplier(id):
    deleted_supplier = delete_supplier_service(id)
    if deleted_supplier:
        return jsonify({"message": "Supplier deleted", "id": deleted_supplier.id}), 200
    return jsonify({'error': 'Supplier not found'}), 404

@suppliers_bp.route('/<int:id>', methods=['GET'])
#@token_required    
def get_supplier_by_id(id):
    supplier = get_supplier_by_id_service(id)
    if supplier:
        return jsonify({
            "id": supplier.id,
            "name": supplier.name,
            "contact": supplier.contact,
            "phone": supplier.phone,
            "email": supplier.email
        })
    return jsonify({'error': 'Supplier not found'}), 404