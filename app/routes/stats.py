from flask import Blueprint, jsonify
from http import HTTPStatus
from sqlalchemy import func
from ..extensions import db
from ..models.product import Product
from ..models.sale import Sale
from ..sales_data import SALES_DATA

bp = Blueprint("stats", __name__)

@bp.get("/sales-data")
def get_sales_data():
    return jsonify([record.__dict__ for record in SALES_DATA]), HTTPStatus.OK

@bp.get("/products-by-category")
def products_by_category():
    rows = db.session.query(Product.category, func.count(Product.id)).group_by(Product.category).all()
    if not rows:
        return jsonify([]), HTTPStatus.OK
    return jsonify([{"name": c, "value": n} for c, n in rows]), HTTPStatus.OK

@bp.get("/availability")
def availability():
    total = db.session.query(func.count(Product.id)).scalar() or 0
    avail = db.session.query(func.count(Product.id)).filter(Product.isAvailable.is_(True)).scalar() or 0
    return jsonify([{"name": "Disponible", "value": avail}, {"name": "Indisponible", "value": max(0, total - avail)}]), HTTPStatus.OK

@bp.get("/sales-monthly")
def sales_monthly():
    rows = (
        db.session.query(func.strftime("%Y-%m", Sale.createdAt), func.sum(Sale.total))
        .group_by(func.strftime("%Y-%m", Sale.createdAt))
        .order_by(func.strftime("%Y-%m", Sale.createdAt))
        .all()
    )
    return jsonify([{"name": "Ventes (€)", "series": [{"name": m, "value": float(t)} for m, t in rows]}]), HTTPStatus.OK
