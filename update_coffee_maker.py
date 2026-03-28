import sqlite3

conn = sqlite3.connect('instance/ecommerce.db')
cursor = conn.cursor()

# Update just the Coffee Maker image
new_image = "https://images.unsplash.com/photo-1559525839-b184a4d698c7?w=600&q=80"
cursor.execute("UPDATE product SET image = ? WHERE name = ?", (new_image, 'Coffee Maker'))

conn.commit()
conn.close()
print("Updated Coffee Maker image successfully.")
