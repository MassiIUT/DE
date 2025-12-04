# backend_flask/app/services/sale_service.py
from typing import List, Dict
from ..repositories.sale_repo import sale_repo
from ..repositories.product_repo import product_repo

class SaleService:
    def list(self) -> List[Dict]:
        sales = sale_repo.list()
        return [
            {
                "id": s.id,
                "product_id": s.product_id,
                "quantity": s.quantity,
                "total": s.total,
                "createdAt": s.createdAt.isoformat()
            } for s in sales
        ]

    def create(self, product_id: int, quantity: int) -> Dict:
        p = product_repo.get(product_id)
        if not p:
            raise ValueError("Product not found")
        total = round(p.price * quantity, 2)
        s = sale_repo.create(product_id=product_id, quantity=quantity, total=total)
        return {"id": s.id, "product_id": s.product_id, "quantity": s.quantity, "total": s.total, "createdAt": s.createdAt.isoformat()}

sale_service = SaleService()
