from models.product import Producto
from models.categoria import Categoria
from models.proveedor import Proveedor
from models import db

def listar_productos():
    return Producto.query.all()

def registrar_producto(data):
    nuevo = Producto(
        codigo=data['codigo'],
        nombre=data['nombre'],
        descripcion=data.get('descripcion', ''),
        precio=data['precio'],
        cantidad=data['cantidad'],
        stock_minimo=data.get('stock_minimo', 5),
        categoria_id=data.get('categoria_id'),
        proveedor_id=data.get('proveedor_id')
    )
    db.session.add(nuevo)
    db.session.commit()
    return nuevo

def actualizar_producto(id, data):
    producto = Producto.query.get(id)
    if not producto:
        return None
    for key, value in data.items():
        setattr(producto, key, value)
    db.session.commit()
    return producto

def eliminar_producto(id):
    producto = Producto.query.get(id)
    if producto:
        db.session.delete(producto)
        db.session.commit()
    return producto

def alertas_bajo_stock():
    return Producto.query.filter(Producto.cantidad <= Producto.stock_minimo).all()
