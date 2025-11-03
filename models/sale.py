from . import db
from datetime import datetime

class Sale(db.Model):
    __tablename__ = 'sale'
    id = db.Column(db.Integer, primary_key=True)
    customer_name = db.Column(db.String(100), nullable=False)
    customer_email = db.Column(db.String(100), nullable=False)
    sale_date = db.Column(db.DateTime, default=datetime.utcnow)
    total_amount = db.Column(db.Float, nullable=False)
   # payment_method_id = db.Column(db.Integer, db.ForeignKey('payment_method.id'), nullable=False)
    tenant_id = db.Column(db.String(50))
    # Relación hacia el método de pago
    payment_method_id = db.Column(db.Integer, db.ForeignKey('payment_method.id'), nullable=False)
    payment_method = db.relationship('PaymentMethod', lazy=True)
