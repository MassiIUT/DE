# backend_flask/app/seed.py
from .extensions import db
from .models.product import Product

def seed():
    if Product.query.count() > 0:
        return
    demo = [
        dict(name="Baguette tradition", category="bread", imageUrl="https://images.unsplash.com/photo-1549931319-a545dcf3bc73?q=80&w=1200&auto=format",
             description="Farine de blé, croûte croustillante, mie alvéolée.", price=1.3, isAvailable=True),
        dict(name="Pain au chocolat", category="viennoiserie", imageUrl="https://images.unsplash.com/photo-1568051243853-602a5a3a6f0d?q=80&w=1200&auto=format",
             description="Feuilletage pur beurre, barres de chocolat.", price=1.1, isAvailable=True),
        dict(name="Éclair au café", category="patisserie", imageUrl="https://images.unsplash.com/photo-1606491956689-2c94b0d5c2f0?q=80&w=1200&auto=format",
             description="Pâte à choux, crème café, fondant.", price=2.9, isAvailable=False),
    ]
    for d in demo:
        db.session.add(Product(**d))
    db.session.commit()
