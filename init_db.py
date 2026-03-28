from app import app
from models import db, User, Product

def init_db():
    with app.app_context():
        # Create all tables
        db.create_all()

        # Create admin user
        admin = User.query.filter_by(username='admin').first()
        if not admin:
            admin = User(username='admin', email='admin@example.com', is_admin=True)
            admin.set_password('admin123')
            db.session.add(admin)

        # Add sample products
        if Product.query.count() == 0:
            products = [
                Product(
                    name='Wireless Headphones',
                    description='High-quality wireless headphones with noise cancellation and 30-hour battery life.',
                    price=199.99,
                    category='Electronics',
                    stock=50,
                    image='wireless_headphones.jpg'
                ),
                Product(
                    name='Smart Watch',
                    description='Feature-rich smartwatch with heart rate monitoring, GPS, and water resistance.',
                    price=299.99,
                    category='Electronics',
                    stock=30,
                    image='smart_watch.jpg'
                ),
                Product(
                    name='Coffee Maker',
                    description='Programmable coffee maker with thermal carafe and brew strength control.',
                    price=89.99,
                    category='Appliances',
                    stock=25,
                    image='coffee_maker.jpg'
                ),
                Product(
                    name='Yoga Mat',
                    description='Non-slip yoga mat made from eco-friendly materials, 6mm thick.',
                    price=29.99,
                    category='Sports & Fitness',
                    stock=100,
                    image='yoga_mat.jpg'
                ),
                Product(
                    name='Bluetooth Speaker',
                    description='Portable Bluetooth speaker with 360-degree sound and waterproof design.',
                    price=79.99,
                    category='Electronics',
                    stock=40,
                    image='bluetooth_speaker.jpg'
                ),
                Product(
                    name='Desk Lamp',
                    description='LED desk lamp with adjustable brightness and USB charging port.',
                    price=49.99,
                    category='Home & Office',
                    stock=60,
                    image='desk_lamp.jpg'
                )
            ]
            for product in products:
                db.session.add(product)

        db.session.commit()
        print("Database initialized with sample data!")

if __name__ == '__main__':
    init_db()