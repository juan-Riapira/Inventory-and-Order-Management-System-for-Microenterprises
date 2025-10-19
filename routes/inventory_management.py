from flask import Blueprint, jsonify, request
from services.invetory_management import (
    listar_productos, registrar_producto, actualizar_producto, eliminar_producto, alertas_bajo_stock
)

inventario_bp = Blueprint('inventario', __name__)

@inventario_bp.get('/')
def obtener_productos():
    productos = listar_productos()
    return jsonify([{
        "id": p.id,
        "codigo": p.codigo,
        "nombre": p.nombre,
        "precio": p.precio,
        "cantidad": p.cantidad
    } for p in productos])

@inventario_bp.post('/')
def crear_producto():
    data = request.json
    nuevo = registrar_producto(data)
    return jsonify({"mensaje": "Producto registrado", "id": nuevo.id}), 201

@inventario_bp.put('/<int:id>')
def editar_producto(id):
    data = request.json
    producto = actualizar_producto(id, data)
    if not producto:
        return jsonify({"error": "Producto no encontrado"}), 404
    return jsonify({"mensaje": "Producto actualizado"})

@inventario_bp.delete('/<int:id>')
def borrar_producto(id):
    producto = eliminar_producto(id)
    if not producto:
        return jsonify({"error": "Producto no encontrado"}), 404
    return jsonify({"mensaje": "Producto eliminado"})

@inventario_bp.get('/alertas')
def obtener_alertas():
    productos = alertas_bajo_stock()
    return jsonify([{
        "nombre": p.nombre,
        "cantidad": p.cantidad,
        "stock_minimo": p.stock_minimo
    } for p in productos])
