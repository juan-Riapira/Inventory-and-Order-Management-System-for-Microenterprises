from . import db

class Category(db.Model):
    __tablename__ = 'category'  # nombre exacto en MySQL

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(255))

