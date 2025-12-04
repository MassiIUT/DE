# backend_flask/app/repositories/sale_repo.py
from typing import Iterable
from ..extensions import db
from ..models.sale import Sale

class SaleRepository:
    def list(self) -> Iterable[Sale]:
        return Sale.query.order_by(Sale.id.desc()).all()

    def create(self, **data) -> Sale:
        s = Sale(**data)
        db.session.add(s)
        db.session.commit()
        return s

sale_repo = SaleRepository()
