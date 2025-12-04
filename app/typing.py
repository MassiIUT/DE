from .models.product import Product

def to_out_dto(p: Product) -> dict:
    return {
        "id": p.id,
        "name": p.name,
        "category": p.category,
        "imageUrl": p.imageUrl,
        "description": p.description,
        "price": p.price,
        "isAvailable": p.isAvailable,
    }
