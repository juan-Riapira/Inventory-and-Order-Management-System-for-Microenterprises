from . import db

class PaymentMethod(db.Model):
    __tablename__ = 'payment_method'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    description = db.Column(db.String(200))
    tenant_id = db.Column(db.String(50))

    # No es necesario backref si la relación no es bidireccional
