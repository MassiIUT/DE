from flask import Flask, jsonify, send_from_directory
from .config import load_config
from .extensions import cors, db
from .routes.products import bp as products_bp
from .routes.images import bp as images_bp
import os
from .routes.stats import bp as stats_bp
def create_app() -> Flask:
    app = Flask(__name__, instance_relative_config=True, static_folder=None)
    load_config(app)
    cors.init_app(app, resources={r"/api/*": {"origins": app.config["CORS_ORIGINS"]}})
    db.init_app(app)

    app.register_blueprint(products_bp, url_prefix="/api/products")
    app.register_blueprint(images_bp,   url_prefix="/api/images")
    app.register_blueprint(stats_bp, url_prefix="/api/stats")

    @app.get("/")
    def index():
        return jsonify({
            "service": "bakery-api",
            "endpoints": ["/health", "/api/products", "/api/images/edit"]
        })
    @app.get("/uploads/<path:filename>")
    def uploads(filename):
        return send_from_directory(os.path.abspath("public/uploads"), filename)

    @app.get("/edited/<path:filename>")
    def edited(filename):
        return send_from_directory(os.path.abspath("public/edited"), filename)

    @app.get("/health")
    def health():
        return jsonify({"ok": True})

    return app
