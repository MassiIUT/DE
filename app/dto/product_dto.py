# backend_flask/app/dto/product_dto.py
# DTO d'entrée/sortie validés avec Pydantic (séance 2). :contentReference[oaicite:3]{index=3}
from pydantic import BaseModel, Field, HttpUrl, ConfigDict
from typing import Literal

Category = Literal["bread", "viennoiserie", "patisserie", "sandwich"]

class ProductInDTO(BaseModel):
    model_config = ConfigDict(strict=True)
    name: str = Field(..., min_length=2, max_length=50)
    category: Category
    imageUrl: HttpUrl
    description: str = Field(..., min_length=2, max_length=200)
    price: float = Field(..., gt=0)
    isAvailable: bool

class ProductOutDTO(ProductInDTO):
    id: int
