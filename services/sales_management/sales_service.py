from models.sale import Sale
from models import db

def list_sales():
    return Sale.query.all()

def register_sale(data):
    new_sale = Sale(
        customer_name=data['customer_name'],
        customer_email=data['customer_email'],
        sale_date=data.get('sale_date'),
        total_amount=data["total_amount"],
        tenant_id=data.get('tenant_id', None),
        payment_method_id=data.get('payment_method_id', None),
     

    )
    db.session.add(new_sale)
    db.session.commit()
    return new_sale

def update_sale(id, data):
    sale = Sale.query.get(id)
    if not sale:
        return None
    for key, value in data.items():
        setattr(sale, key, value)
    db.session.commit()
    return sale

def delete_sale(id):
    sale = Sale.query.get(id)
    if sale:
        db.session.delete(sale)
        db.session.commit()
    return sale

def get_sale_by_id(id):
    return Sale.query.get(id)

