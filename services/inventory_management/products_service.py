from models.product import Product
from models import db

def get_products():
    return Product.query.all()

def create_product(data):
    new_product = Product(
        code=data['code'],
        name=data['name'],
        description=data.get('description', ''),
        price=data['price'],
        quantity=data['quantity'],
        minimum_stock=data.get('minimum_stock', 5),
        category_id=data.get('category_id'),
        supplier_id=data.get('supplier_id'),
        tenant_id=data.get('tenant_id', None)
    )
    db.session.add(new_product)
    db.session.commit()
    return new_product

def update_product(id, data):
    product = Product.query.get(id)
    if not product:
        return None
    for key, value in data.items():
        setattr(product, key, value)
    db.session.commit()
    return product

def delete_product(id):
    product = Product.query.get(id)
    if product:
        db.session.delete(product)
        db.session.commit()
    return product

def get_low_stock_alerts():
    return Product.query.filter(Product.quantity <= Product.minimum_stock).all()


def get_product_by_id(id):
    return Product.query.get(id)