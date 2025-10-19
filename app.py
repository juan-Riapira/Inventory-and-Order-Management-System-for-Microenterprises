from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from models import db
from routes.inventory_management import inventario_bp

app = Flask(__name__)
app.config.from_object('config.Config')

CORS(app)
JWTManager(app)
db.init_app(app)

app.register_blueprint(inventario_bp, url_prefix="/api/inventario")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
