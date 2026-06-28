from flask import Flask

from routes.home import home
from routes.auth import auth
from routes.products import products
from routes.cart import cart
from routes.admin import admin


def create_app():
    app = Flask(__name__)

    app.register_blueprint(home)
    app.register_blueprint(auth)
    app.register_blueprint(products)
    app.register_blueprint(cart)
    app.register_blueprint(admin)

    return app