from models.category import Category
from models import db

def list_categories():
    return Category.query.all()

def register_category(data):
    new_category = Category(
        name = data["name"],
        description = data.get("description", "")
    )
    db.session.add(new_category)
    db.session.commit()
    return new_category

def update_category(id, data):
    Category = Category.query.get(id)
    if not Category:
        return None
    for key, value in data.items():
        setattr(Category, key, value)
    db.session.commit()
    return Category

def delete_category(id):
    Category = Category.query.get(id)
    if Category:
        db.session.delete(Category)
        db.session.commit()
    return Category


def get_category_by_id(id):
    return Category.query.get(id)