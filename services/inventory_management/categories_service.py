from models.category import Category
from models import db

def get_categories():
    return Category.query.all()

def create_category(data):
    new_category = Category(
        name = data["name"],
        description = data.get("description", "")
    )
    db.session.add(new_category)
    db.session.commit()
    return new_category

def update_category(id, data):
    category = Category.query.get(id)
    if not category:
        return None
    for key, value in data.items():
        setattr(category, key, value)
    db.session.commit()
    return category

def delete_category(id):
    category = Category.query.get(id)
    if category:
        db.session.delete(category)
        db.session.commit()
    return category


def get_category_by_id(id):
    return Category.query.get(id)