from . import db
from datetime import datetime

class Order(db.Model):
    __tablename__ = 'orders'

    id = db.Column(db.Integer, primary_key=True)
    customer_name = db.Column(db.String(150), nullable=False)
    customer_phone = db.Column(db.String(20))
    order_date = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(50), default='pending')  # pending, processing, delivered
    delivery_date = db.Column(db.DateTime, nullable=True)
    tenant_id = db.Column(db.String(50))

    # relación con OrderItem
    items_id = db.Column(db.Integer, db.ForeignKey('order_item.id'))
    item = db.relationship('OrderItem', lazy=True)

   