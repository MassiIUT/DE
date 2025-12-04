# backend_flask/app/routes/sales.py
from flask import Blueprint, request, jsonify
from http import HTTPStatus
from ..services.sale_service import sale_service

bp = Blueprint("sales", __name__)

@bp.get("/")
def list_sales():
    return jsonify(sale_service.list()), HTTPStatus.OK

@bp.post("/")
def create_sale():
    body = request.json or {}
    try:
        pid = int(body.get("product_id"))
        qty = int(body.get("quantity") or 1)
        if qty <= 0:
            raise ValueError("quantity must be > 0")
        created = sale_service.create(pid, qty)
        return jsonify(created), HTTPStatus.CREATED
    except Exception as e:
        return jsonify({"error": str(e)}), HTTPStatus.BAD_REQUEST
