# backend_flask/app/services/product_service.py
# Couche métier indépendante HTTP. :contentReference[oaicite:4]{index=4}
from typing import Optional, List, Dict
from ..typing import to_out_dto
from ..repositories.product_repo import product_repo
from ..models.product import Product

class ProductService:
    def list(self) -> List[Dict]:
        return [to_out_dto(p) for p in product_repo.list()]

    def get(self, pid: int) -> Optional[Dict]:
        p = product_repo.get(pid)
        return to_out_dto(p) if p else None

    def create(self, data: dict) -> Dict:
        p = product_repo.create(**data)
        return to_out_dto(p)

    def update(self, pid: int, partial: dict) -> Optional[Dict]:
        p = product_repo.update(pid, **partial)
        return to_out_dto(p) if p else None

    def delete(self, pid: int) -> bool:
        return product_repo.delete(pid)

product_service = ProductService()
