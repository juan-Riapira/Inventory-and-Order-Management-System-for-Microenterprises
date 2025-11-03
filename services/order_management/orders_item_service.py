from models.order_item import OrderItem
from models import db
from models.product import Product

def list_order_items():
    return OrderItem.query.all()

def create_order_item(data):
    product = Product.query.get(data["product_id"])
    if not product:
        return None

    subtotal = product.price * data["quantity"]

    new_item = OrderItem(
        order_id=data["order_id"],
        product_id=data["product_id"],
        quantity=data["quantity"],
        unit_price=product.price,
        subtotal=subtotal,
        tenant_id=data.get("tenant_id")
    )
    db.session.add(new_item)
    db.session.commit()
    return new_item

def update_order_item(id, data):
    item = OrderItem.query.get(id)
    if not item:
        return None
    for key, value in data.items():
        setattr(item, key, value)
    db.session.commit()
    return item

def delete_order_item(id):
    item = OrderItem.query.get(id)
    if item:
        db.session.delete(item)
        db.session.commit()
    return item

def list_order_items(order_id):
    return OrderItem.query.filter_by(order_id=order_id).all()

