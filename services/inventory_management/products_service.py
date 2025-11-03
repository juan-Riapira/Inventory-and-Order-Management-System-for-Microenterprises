from models.product import Product
from models import db

def listar_productos():
    return Product.query.all()

def registrar_producto(data):
    nuevo = Product(
        code=data['code'],
        name=data['name'],
        description=data.get('description', ''),
        price=data['price'],
        quantity=data['quantity'],
        minimum_stock=data.get('minimum_stock', 5),
        category_id=data.get('category_id'),
        supplier_id=data.get('supplier_id')
    )
    db.session.add(nuevo)
    db.session.commit()
    return nuevo

def actualizar_producto(id, data):
    producto = Product.query.get(id)
    if not producto:
        return None
    for key, value in data.items():
        setattr(producto, key, value)
    db.session.commit()
    return producto

def eliminar_producto(id):
    producto = Product.query.get(id)
    if producto:
        db.session.delete(producto)
        db.session.commit()
    return producto

def alertas_bajo_stock():
    return Product.query.filter(Product.quantity <= Product.minimum_stock).all()


def obtener_producto_por_id(id):
    return Product.query.get(id)