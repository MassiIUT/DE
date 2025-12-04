# backend_flask/run.py
from app import create_app
from app.extensions import db
from app.seed import seed
import os

app = create_app()

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        seed()
    port = int(os.getenv("PORT", "5001"))
    app.run(host="0.0.0.0", port=port, debug=app.config.get("DEBUG", True))
