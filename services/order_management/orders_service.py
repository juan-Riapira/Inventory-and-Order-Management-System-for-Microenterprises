from models.order import Order
from models import db

def list_orders():
    return Order.query.all()

def register_order(data):
    new_order = Order(
        customer_name=data["customer_name"],
        customer_phone=data.get("customer_phone"),
        status=data.get("status", "pending"),
        delivery_date=data.get("delivery_date"),
        tenant_id=data.get("tenant_id")
    )
    db.session.add(new_order)
    db.session.commit()
    return new_order

def update_order(id, data):
    order = Order.query.get(id)
    if not order:
        return None
    for key, value in data.items():
        setattr(order, key, value)
    db.session.commit()
    return order

def delete_order(id):
    order = Order.query.get(id)
    if order:
        db.session.delete(order)
        db.session.commit()
    return order