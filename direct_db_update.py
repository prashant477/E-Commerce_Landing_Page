import sqlite3

image_map = {
    "Desk Lamp": "https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=600&q=80",
    "Bluetooth Speaker": "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=600&q=80",
    "Yoga Mat": "https://images.unsplash.com/photo-1592432678016-e910b452f9a2?w=600&q=80",
    "Coffee Maker": "https://images.unsplash.com/photo-1517668808822-9ebb02f2a0e6?w=600&q=80",
    "Smart Watch": "https://images.unsplash.com/photo-1579586337278-3befd40fd17a?w=600&q=80",
    "Wireless Headphones": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600&q=80"
}

conn = sqlite3.connect('instance/ecommerce.db')
cursor = conn.cursor()

cursor.execute("SELECT id, name, price FROM product")
products = cursor.fetchall()

for p in products:
    p_id, name, price = p
    img = image_map.get(name, "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600&q=80")
    
    inr_val = int(price * 83)
    inr_val = (inr_val // 100) * 100 + 99
    
    cursor.execute("UPDATE product SET image = ?, price = ? WHERE id = ?", (img, float(inr_val), p_id))

conn.commit()
conn.close()
print("Updated database successfully via sqlite3 directly.")
