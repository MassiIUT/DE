# backend_flask/app/routes/products.py
# Router + Controller : validation DTO d'entrée et statuts HTTP (200/201/204/404). :contentReference[oaicite:5]{index=5} :contentReference[oaicite:6]{index=6}
from flask import Blueprint, request, jsonify
from http import HTTPStatus
from pydantic import ValidationError
from ..dto.product_dto import ProductInDTO
from ..services.product_service import product_service

bp = Blueprint("products", __name__)

@bp.get("/")
def list_products():
    return jsonify(product_service.list()), HTTPStatus.OK

@bp.get("/<int:pid>")
def get_product(pid: int):
    p = product_service.get(pid)
    if not p:
        return jsonify({"error": "Not found"}), HTTPStatus.NOT_FOUND
    return jsonify(p), HTTPStatus.OK

@bp.post("/")
def create_product():
    try:
        dto = ProductInDTO.model_validate(request.json or {})
    except ValidationError as e:
        return jsonify({"error": e.errors()}), HTTPStatus.UNPROCESSABLE_ENTITY
    created = product_service.create(dto.model_dump())
    return jsonify(created), HTTPStatus.CREATED

@bp.patch("/<int:pid>")
def update_product(pid: int):
    # même DTO, mais on accepte la partial update côté controller
    data = request.json or {}
    # optionnel: on peut re-valider en forçant les champs manquants à leurs valeurs existantes
    updated = product_service.update(pid, data)
    if not updated:
        return jsonify({"error": "Not found"}), HTTPStatus.NOT_FOUND
    return jsonify(updated), HTTPStatus.OK

@bp.delete("/<int:pid>")
def delete_product(pid: int):
    ok = product_service.delete(pid)
    if not ok:
        return jsonify({"error": "Not found"}), HTTPStatus.NOT_FOUND
    return ("", HTTPStatus.NO_CONTENT)
