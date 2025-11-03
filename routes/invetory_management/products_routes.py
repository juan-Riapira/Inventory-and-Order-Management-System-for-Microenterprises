from flask import Blueprint, jsonify, request
from auth.keycloak_config import token_required
from services.inventory_management.products_service import (
    listar_productos, registrar_producto, actualizar_producto, eliminar_producto, alertas_bajo_stock,get_producto_por_id
)

inventario_bp = Blueprint('inventario', __name__)

@inventario_bp.get('/')
@token_required
def obtener_productos():
    productos = listar_productos()
    return jsonify([{
        "id": p.id,
        "code": p.code,
        "name": p.name,
        "price": p.price,
        "quantity": p.quantity
    } for p in productos])

@inventario_bp.post('/')
@token_required
def crear_producto():
    data = request.json
    nuevo = registrar_producto(data)
    return jsonify({"mensaje": "Producto registrado", "id": nuevo.id}), 201

@inventario_bp.put('/<int:id>')
@token_required
def editar_producto(id):
    data = request.json
    producto = actualizar_producto(id, data)
    if not producto:
        return jsonify({"error": "Producto no encontrado"}), 404
    return jsonify({"mensaje": "Producto actualizado"})

@inventario_bp.delete('/<int:id>')
@token_required
def borrar_producto(id):
    producto = eliminar_producto(id)
    if not producto:
        return jsonify({"error": "Producto no encontrado"}), 404
    return jsonify({"mensaje": "Producto eliminado"})

@inventario_bp.get('/alertas')
@token_required
def obtener_alertas():
    productos = alertas_bajo_stock()
    return jsonify([{
        "name": p.name,
        "quantity": p.quantity,
        "minimum_stock": p.minimum_stock
    } for p in productos])

@inventario_bp.get('/<int:id>')
@token_required
def obtener_producto_por_id(id):
    producto = get_producto_por_id(id)
    if producto:
        return jsonify({
            "id": producto.id,
            "code": producto.code,
            "name": producto.name,
            "price": producto.price,
            "quantity": producto.quantity
        })
    return jsonify({"error": "Producto no encontrado"}), 404