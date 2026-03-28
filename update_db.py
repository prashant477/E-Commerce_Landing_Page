from app import app, db
from models import Product

image_map = {
    "Desk Lamp": "https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=600&q=80",
    "Bluetooth Speaker": "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=600&q=80",
    "Yoga Mat": "https://images.unsplash.com/photo-1592432678016-e910b452f9a2?w=600&q=80",
    "Coffee Maker": "https://images.unsplash.com/photo-1517668808822-9ebb02f2a0e6?w=600&q=80",
    "Smart Watch": "https://images.unsplash.com/photo-1579586337278-3befd40fd17a?w=600&q=80",
    "Wireless Headphones": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600&q=80"
}

with app.app_context():
    products = Product.query.all()
    for p in products:
        # Assign image based on name
        if p.name in image_map:
            p.image = image_map[p.name]
        
        # Determine realistic INR price
        # Previously $49.99 for lamp -> ~ 2499 INR
        # $79.99 -> 4999 INR
        # We can just multiply by 83 and round to ending in 9
        inr_val = int(p.price * 83)
        # make it end in 99
        inr_val = (inr_val // 100) * 100 + 99
        p.price = float(inr_val)
        
    db.session.commit()
    print("Database updated with localized images and INR prices!")
