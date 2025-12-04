import os
from pathlib import Path
from dotenv import load_dotenv

def _ensure_dir(path: str):
    p = Path(path)
    if p.exists() and p.is_file():
        p.unlink()
    p.mkdir(parents=True, exist_ok=True)

def load_config(app):
    load_dotenv()
    app.config.update(
        SECRET_KEY=os.getenv("SECRET_KEY", "dev-secret"),
        SQLALCHEMY_DATABASE_URI=os.getenv("DATABASE_URL", "sqlite:///bakery.db"),
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
        CORS_ORIGINS=os.getenv("CORS_ORIGINS", "http://localhost:4200").split(","),
        BASE_URL=os.getenv("BASE_URL", "http://localhost:5001"),
        MAX_CONTENT_LENGTH=20 * 1024 * 1024,
        UPLOAD_DIR=str(Path("public/uploads").resolve()),
        EDITED_DIR=str(Path("public/edited").resolve()),
    )
    _ensure_dir(app.config["UPLOAD_DIR"])
    _ensure_dir(app.config["EDITED_DIR"])
