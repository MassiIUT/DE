# backend_flask/app/repositories/product_repo.py
from typing import Optional, Iterable
from ..extensions import db
from ..models.product import Product

class ProductRepository:
    def list(self) -> Iterable[Product]:
        return Product.query.order_by(Product.id.asc()).all()

    def get(self, pid: int) -> Optional[Product]:
        return Product.query.get(pid)

    def create(self, **data) -> Product:
        p = Product(**data)
        db.session.add(p)
        db.session.commit()
        return p

    def update(self, pid: int, **partial) -> Optional[Product]:
        p = Product.query.get(pid)
        if not p:
            return None
        for k, v in partial.items():
            setattr(p, k, v)
        db.session.commit()
        return p

    def delete(self, pid: int) -> bool:
        p = Product.query.get(pid)
        if not p:
            return False
        db.session.delete(p)
        db.session.commit()
        return True

product_repo = ProductRepository()
