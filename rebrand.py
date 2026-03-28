import os
import shutil
import sqlite3

# 1. Copy image to static/uploads
source_img = r"C:\Users\Prashant Kumar\.gemini\antigravity\brain\8be03a40-565a-406d-a821-2cd1e7d5846f\espresso_machine_1774241675772.png"
dest_img = r"static/uploads/espresso_machine.png"
os.makedirs("static/uploads", exist_ok=True)
shutil.copy(source_img, dest_img)

# 2. Update DB
conn = sqlite3.connect('instance/ecommerce.db')
c = conn.cursor()
c.execute("UPDATE product SET image = ? WHERE name = 'Coffee Maker'", ("espresso_machine.png",))
conn.commit()
conn.close()

# 3. Replace text in templates
template_dir = 'templates'
for fname in os.listdir(template_dir):
    if fname.endswith('.html'):
        fpath = os.path.join(template_dir, fname)
        with open(fpath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Replace
        new_content = content.replace('Aura', 'NexaCart').replace('AURA', 'NEXA')
        
        if content != new_content:
            with open(fpath, 'w', encoding='utf-8') as f:
                f.write(new_content)
                
print("Rebranding to NexaCart and Coffee Maker Image updated successfully.")
