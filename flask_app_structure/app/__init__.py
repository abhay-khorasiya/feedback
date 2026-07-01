from flask import Flask
from routes.auth import auth_bp # logic blueprint

def create_app():
    app = Flask("__name__")

    app.secret_key = "Abhay"

    app.register_blueprint(auth_bp)

    return app