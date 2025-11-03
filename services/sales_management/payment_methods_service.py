from models.payment_method import PaymentMethod
from models import db

def list_payment_methods():
    return PaymentMethod.query.all()

def register_payment_method(data):
    new_method = PaymentMethod(
        name=data['name'],
        description=data.get('description', ''),
        tenant_id=data.get('tenant_id', None)
    )
    db.session.add(new_method)
    db.session.commit()
    return new_method

def update_payment_method(id, data):
    method = PaymentMethod.query.get(id)
    if not method:
        return None
    for key, value in data.items():
        setattr(method, key, value)
    db.session.commit()
    return method

def delete_payment_method(id):
    method = PaymentMethod.query.get(id)
    if method:
        db.session.delete(method)
        db.session.commit()
    return method