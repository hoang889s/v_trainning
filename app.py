from flask import Flask
from config import Config
from routes.word_routes import word_bp
def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    app.register_blueprint(word_bp,url_prefix="/api")
    return app
if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
    