
from services.inventory_management.categories_service import list_categories
from flask import jsonify, request
from flask import Blueprint
from services.inventory_management.categories_service import (
    list_categories,
    register_category,
    update_category,
    delete_category,
    get_category_by_id
)
from auth.keycloak_config import token_required


categories_bp = Blueprint('categories', __name__)

@categories_bp.get('/')
#@token_required
def get_categories():
    categories = list_categories()
    return jsonify([{
        "id": c.id,
        "name": c.name,
        "description": c.description
    } for c in categories])


@categories_bp.post('/')
@token_required
def create_category():
    data = request.get_json()
    new_category = register_category(data)
    return jsonify({"mensaje": "Categoría registrada", "id": new_category.id}), 201

@categories_bp.put('/<int:id>')
@token_required
def update_category(id):
    data = request.get_json()
    category = update_category(id, data)
    if not category:
        return jsonify({"error": "Categoría no encontrada"}), 404
    return jsonify({"mensaje": "Categoría actualizada", "id": category.id}), 200

@categories_bp.delete('/<int:id>')
@token_required
def delete_category(id):
    deleted = delete_category(id)
    if not deleted:
        return jsonify({"error": "Categoría no encontrada"}), 404
    return jsonify({"mensaje": "Categoría eliminada"}), 200

@categories_bp.get('/<int:id>')
#@token_required
def get_category_by_id(id):
    category = get_category_by_id(id)
    if category:
        return jsonify({
            "id": category.id,
            "name": category.name,
            "description": category.description
        }), 200
    return jsonify({"error": "Categoría no encontrada"}), 404