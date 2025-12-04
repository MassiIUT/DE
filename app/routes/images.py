# backend_flask/app/routes/images.py
from flask import Blueprint, current_app, request, jsonify
from werkzeug.utils import secure_filename
from pathlib import Path
from http import HTTPStatus
from ..utils.image_edit import edit_image

bp = Blueprint("images", __name__)
ALLOWED = {"jpg","jpeg","png","webp","avif"}

@bp.post("/edit")
def edit():
    if "file" not in request.files:
        return jsonify({"error": "No file"}), HTTPStatus.BAD_REQUEST
    f = request.files["file"]
    if f.filename == "":
        return jsonify({"error": "Empty filename"}), HTTPStatus.BAD_REQUEST

    ext = Path(f.filename).suffix[1:].lower()
    if ext not in ALLOWED:
        return jsonify({"error": f"Unsupported format: {ext}"}), HTTPStatus.BAD_REQUEST

    upload_dir = Path(current_app.config["UPLOAD_DIR"])
    edited_dir = Path(current_app.config["EDITED_DIR"])
    upload_dir.mkdir(parents=True, exist_ok=True)
    edited_dir.mkdir(parents=True, exist_ok=True)

    name = secure_filename(f.filename)
    src_path = str(upload_dir / name)
    f.save(src_path)

    width = request.form.get("width", type=int)
    height = request.form.get("height", type=int)
    rotate = request.form.get("rotate", type=int)
    quality = request.form.get("quality", type=int) or 85
    fmt = request.form.get("format", type=str)
    grayscale = request.form.get("grayscale", type=str) in ("1","true","True","on")

    out_path = edit_image(src_path, str(edited_dir),
                          width=width, height=height, rotate=rotate,
                          quality=quality, fmt=fmt, grayscale=grayscale)

    base = current_app.config["BASE_URL"].rstrip("/")
    rel = Path(out_path).relative_to(Path("public"))
    return jsonify({"url": f"{base}/{rel.as_posix()}"}), HTTPStatus.CREATED
