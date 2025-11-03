from flask import jsonify, request
from flask import Blueprint
from services.inventory_management.categories_service import (
    get_categories as get_categories_service,
    create_category as create_category_service,
    update_category as update_category_service,
    delete_category as delete_category_service,
    get_category_by_id as get_category_by_id_service
)
from auth.keycloak_config import token_required


categories_bp = Blueprint('categories', __name__)

@categories_bp.get('/')
#@token_required
def get_categories():
    categories = get_categories_service()
    return jsonify([{
        "id": c.id,
        "name": c.name,
        "description": c.description
    } for c in categories])


@categories_bp.post('/')
#@token_required
def create_category():
    data = request.get_json()
    new_category = create_category_service(data)
    return jsonify({"message": "Category registered", "id": new_category.id}), 201

@categories_bp.put('/<int:id>')
#@token_required
def update_category(id):
    data = request.get_json()
    category = update_category_service(id, data)
    if not category:
        return jsonify({"error": "Category not found"}), 404
    return jsonify({"message": "Category updated", "id": category.id}), 200

@categories_bp.delete('/<int:id>')
#@token_required
def delete_category(id):
    deleted = delete_category_service(id)
    if not deleted:
        return jsonify({"error": "Category not found"}), 404
    return jsonify({"message": "Category deleted"}), 200

@categories_bp.get('/<int:id>')
#@token_required
def get_category_by_id(id):
    category = get_category_by_id_service(id)
    if category:
        return jsonify({
            "id": category.id,
            "name": category.name,
            "description": category.description
        }), 200
    return jsonify({"error": "Category not found"}), 404