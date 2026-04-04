import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from django.contrib.auth.models import User
from store.models import Category, Product

categories_data = [
    ('Electronics', '⚡', 'Latest gadgets and electronic devices'),
    ('Clothing', '👕', 'Fashion for everyone'),
    ('Books', '📚', 'Knowledge and entertainment'),
    ('Sports', '⚽', 'Sports equipment and gear'),
    ('Home & Garden', '🏡', 'Everything for your home'),
    ('Beauty', '💄', 'Beauty and personal care'),
]

products_data = [
    # Electronics
    ('Wireless Noise-Cancelling Headphones', 'Electronics', 199.99, 299.99, 45, True, 4.8, 1240),
    ('4K Smart LED TV 55"', 'Electronics', 649.99, 899.99, 20, True, 4.7, 856),
    ('Mechanical Gaming Keyboard', 'Electronics', 89.99, 129.99, 75, False, 4.6, 432),
    ('Portable Bluetooth Speaker', 'Electronics', 49.99, 79.99, 100, True, 4.5, 987),
    ('Smartwatch Pro Series', 'Electronics', 279.99, 349.99, 30, True, 4.9, 2134),
    ('Wireless Earbuds', 'Electronics', 129.99, 179.99, 60, False, 4.7, 678),

    # Clothing
    ('Premium Cotton Hoodie', 'Clothing', 59.99, 89.99, 150, True, 4.6, 543),
    ('Slim Fit Chino Pants', 'Clothing', 44.99, 64.99, 200, False, 4.4, 321),
    ('Classic Denim Jacket', 'Clothing', 79.99, 109.99, 80, True, 4.8, 789),
    ('Running Sneakers', 'Clothing', 99.99, 139.99, 90, True, 4.7, 1023),

    # Books
    ('Python Programming Masterclass', 'Books', 34.99, None, 500, True, 4.9, 3421),
    ('The Art of Design Thinking', 'Books', 24.99, 34.99, 300, False, 4.6, 876),
    ('Machine Learning Fundamentals', 'Books', 39.99, None, 250, True, 4.8, 1654),

    # Sports
    ('Yoga Mat Premium', 'Sports', 29.99, 49.99, 200, False, 4.7, 2341),
    ('Adjustable Dumbbell Set', 'Sports', 149.99, 199.99, 40, True, 4.9, 543),
    ('Resistance Bands Kit', 'Sports', 19.99, 34.99, 350, False, 4.5, 1876),

    # Home & Garden
    ('Aromatherapy Diffuser', 'Home & Garden', 39.99, 59.99, 120, True, 4.6, 987),
    ('Indoor Plant Set (3 pcs)', 'Home & Garden', 34.99, None, 80, False, 4.8, 432),
    ('Smart LED Desk Lamp', 'Home & Garden', 44.99, 69.99, 90, True, 4.7, 654),

    # Beauty
    ('Vitamin C Serum 30ml', 'Beauty', 24.99, 39.99, 300, True, 4.8, 4321),
    ('Natural Face Moisturizer', 'Beauty', 19.99, 29.99, 250, False, 4.6, 1234),
    ('Hydrating Sheet Masks (10 pack)', 'Beauty', 14.99, 22.99, 400, True, 4.7, 2876),
]

print("🌱 Seeding database...")

# Categories
cats = {}
for name, icon, desc in categories_data:
    cat, _ = Category.objects.get_or_create(name=name, defaults={'icon': icon, 'description': desc})
    cats[name] = cat

print(f"  ✅ Created {len(cats)} categories")

# Products
count = 0
for item in products_data:
    name, cat_name, price, orig_price, stock, featured, rating, reviews = item
    Product.objects.get_or_create(
        name=name,
        defaults={
            'category': cats[cat_name],
            'description': f'High-quality {name.lower()}. Perfect for everyday use with premium build quality and excellent performance.',
            'price': price,
            'original_price': orig_price,
            'stock': stock,
            'is_featured': featured,
            'rating': rating,
            'review_count': reviews,
        }
    )
    count += 1

print(f"  ✅ Created {count} products")

# Superuser
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print("  ✅ Created superuser: admin / admin123")

print("\n🎉 Database seeded! Run: python manage.py runserver")
