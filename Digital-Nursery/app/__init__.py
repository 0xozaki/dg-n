from flask import Flask



def create_app():
    app2 = Flask(__name__)
    app2.config['SECRET_KEY'] = 'your_secret_key_here'

    # Import and register blueprints
    from .routes import app
    app2.register_blueprint(app)

    return app2
