
from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from models import db
from config import Config
from routes.invetory_management.products_routes import inventario_bp
from routes.invetory_management.categories_routes import categories_bp
from routes.invetory_management.suppliers_routes import suppliers_bp
from routes.sales_management.sale_items_routes import sale_items_bp 
from routes.sales_management.sales_routes import sales_bp
from routes.sales_management.payment_methods_routes import payment_methods_bp
from routes.order_management.orders_routes import orders_bp
from routes.order_management.orders_item_routes import orders_item_bp
from auth.auth_routes import auth_bp

app = Flask(__name__)
app.config.from_object(Config)

CORS(app)
JWTManager(app)
db.init_app(app)

# Login
app.register_blueprint(auth_bp, url_prefix="/api/auth")

# Registrar rutas de inventario
app.register_blueprint(inventario_bp, url_prefix="/api/inventario")
app.register_blueprint(categories_bp, url_prefix="/api/categorias")
app.register_blueprint(suppliers_bp, url_prefix="/api/proveedores")

# Rutas de gestión de ventas
app.register_blueprint(sale_items_bp, url_prefix="/api/sale_items")
app.register_blueprint(sales_bp, url_prefix="/api/sales")
app.register_blueprint(payment_methods_bp, url_prefix="/api/payment_methods")

# Rutas de gestión de pedidos
app.register_blueprint(orders_bp, url_prefix="/api/orders")
app.register_blueprint(orders_item_bp, url_prefix="/api/orders_items")


if __name__ == "__main__":
    app.run(debug=True)