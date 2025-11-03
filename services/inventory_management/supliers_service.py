from models import db
from models.supplier import Supplier

def list_suppliers():
    return Supplier.query.all()

def register_supplier(data):
    new_supplier = Supplier(
        name=data['name'],
        contact=data.get('contact', ''),
        phone=data.get('phone', ''),
        email=data.get('email', '')
    )
    db.session.add(new_supplier)
    db.session.commit()
    return new_supplier

def update_supplier(id, data):
    supplier = Supplier.query.get(id)
    if not supplier:
        return None
    for key, value in data.items():
        setattr(supplier, key, value)
    db.session.commit()
    return supplier

def delete_supplier(id):
    supplier = Supplier.query.get(id)
    if supplier:
        db.session.delete(supplier)
        db.session.commit()
    return supplier

def get_supplier_by_id(id):
    return Supplier.query.get(id)