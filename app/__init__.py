from flask import Flask

from config import Config
from app.extensions import db, migrate

# مدل‌ها
import app.models

# بلوپرینت‌ها
from app.routes.home import home
from app.routes.auth import auth
from app.routes.products import products
from app.routes.cart import cart
from app.routes.admin import admin


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(home)
    app.register_blueprint(auth)
    app.register_blueprint(products)
    app.register_blueprint(cart)
    app.register_blueprint(admin)

    return app