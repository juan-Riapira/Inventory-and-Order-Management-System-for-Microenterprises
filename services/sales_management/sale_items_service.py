from models.sale_item import SaleItem
from models.product import Product
from models import db

def list_sale_items():
    return SaleItem.query.all()

def register_sale_item(data):
    new_item = SaleItem(
        sale_id=data['sale_id'],
        product_id=data['product_id'],
        unit_price=get_product_by_id(data['product_id']),
        quantity=data['quantity'],
        subtotal=data["quantity"] * get_product_by_id(data['product_id']),
        tenant_id=data.get('tenant_id', None)
    )
    db.session.add(new_item)
    db.session.commit()
    return new_item

def update_sale_item(id, data):
    item = SaleItem.query.get(id)
    if not item:
        return None
    for key, value in data.items():
        setattr(item, key, value)
    db.session.commit()
    return item

def delete_sale_item(id):
    item = SaleItem.query.get(id)
    if item:
        db.session.delete(item)
        db.session.commit()
    return item

def get_product_by_id(id):
    product = Product.query.get(id)
    if product:
        return product.price
    return None