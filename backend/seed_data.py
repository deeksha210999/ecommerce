"""
Seed data script - creates admin user and sample data
"""
import asyncio
import sys
sys.path.insert(0, '.')

from sqlalchemy import select
from app.database import AsyncSessionLocal, init_db
from app.models.user import User, UserRole
from app.models.category import Category
from app.models.product import Product
from app.models.cart import Cart
from app.utils.security import hash_password


async def seed():
    await init_db()
    
    async with AsyncSessionLocal() as session:
        # Check if admin exists
        result = await session.execute(select(User).where(User.email == "admin@shopnest.com"))
        admin = result.scalar_one_or_none()
        
        if not admin:
            admin = User(
                name="Admin User",
                email="admin@shopnest.com",
                password_hash=hash_password("admin123"),
                role=UserRole.ADMIN
            )
            session.add(admin)
            print("✅ Admin user created: admin@shopnest.com / admin123")
        else:
            print("ℹ️ Admin user already exists")
        
        # Check if test user exists
        result = await session.execute(select(User).where(User.email == "user@shopnest.com"))
        user = result.scalar_one_or_none()
        
        if not user:
            user = User(
                name="Test User",
                email="user@shopnest.com",
                password_hash=hash_password("user123"),
                role=UserRole.USER
            )
            session.add(user)
            await session.flush()
            
            # Create cart for user
            cart = Cart(user_id=user.id)
            session.add(cart)
            print("✅ Test user created: user@shopnest.com / user123")
        else:
            print("ℹ️ Test user already exists")
        
        # Create categories
        categories_data = [
            {"name": "Electronics", "slug": "electronics", "description": "Electronic devices and gadgets"},
            {"name": "Clothing", "slug": "clothing", "description": "Fashion and apparel"},
            {"name": "Home & Garden", "slug": "home-garden", "description": "Home decor and garden supplies"},
            {"name": "Sports", "slug": "sports", "description": "Sports equipment and accessories"},
        ]
        
        for cat_data in categories_data:
            result = await session.execute(select(Category).where(Category.slug == cat_data["slug"]))
            if not result.scalar_one_or_none():
                session.add(Category(**cat_data))
                print(f"✅ Category created: {cat_data['name']}")
        
        await session.commit()
        
        # Get category IDs for products
        result = await session.execute(select(Category))
        categories = {c.slug: c.id for c in result.scalars().all()}
        
        # Create sample products
        products_data = [
            {"title": "Wireless Headphones", "description": "Premium noise-cancelling wireless headphones with 30hr battery", "price": 199.99, "stock": 50, "category_id": categories.get("electronics")},
            {"title": "Smart Watch Pro", "description": "Fitness tracking smartwatch with heart rate monitor", "price": 299.99, "stock": 30, "category_id": categories.get("electronics")},
            {"title": "Bluetooth Speaker", "description": "Portable waterproof speaker with 360° sound", "price": 79.99, "stock": 100, "category_id": categories.get("electronics")},
            {"title": "USB-C Hub", "description": "7-in-1 USB-C hub with HDMI, USB 3.0, and SD card", "price": 49.99, "stock": 75, "category_id": categories.get("electronics")},
            {"title": "Mechanical Keyboard", "description": "RGB mechanical gaming keyboard with Cherry MX switches", "price": 149.99, "stock": 40, "category_id": categories.get("electronics")},
            {"title": "Cotton T-Shirt", "description": "Premium 100% cotton crew neck t-shirt", "price": 29.99, "stock": 200, "category_id": categories.get("clothing")},
            {"title": "Denim Jeans", "description": "Classic fit denim jeans with stretch comfort", "price": 79.99, "stock": 100, "category_id": categories.get("clothing")},
            {"title": "Running Shoes", "description": "Lightweight running shoes with cushioned sole", "price": 129.99, "stock": 60, "category_id": categories.get("clothing")},
            {"title": "Winter Jacket", "description": "Insulated waterproof winter jacket", "price": 199.99, "stock": 35, "category_id": categories.get("clothing")},
            {"title": "LED Desk Lamp", "description": "Adjustable LED desk lamp with USB charging port", "price": 45.99, "stock": 80, "category_id": categories.get("home-garden")},
            {"title": "Plant Pot Set", "description": "Set of 3 ceramic plant pots with drainage", "price": 34.99, "stock": 120, "category_id": categories.get("home-garden")},
            {"title": "Yoga Mat", "description": "Non-slip yoga mat with carrying strap", "price": 39.99, "stock": 90, "category_id": categories.get("sports")},
            {"title": "Dumbbell Set", "description": "Adjustable dumbbell set 5-25 lbs", "price": 149.99, "stock": 25, "category_id": categories.get("sports")},
        ]
        
        for prod_data in products_data:
            if prod_data["category_id"]:
                result = await session.execute(
                    select(Product).where(Product.title == prod_data["title"])
                )
                if not result.scalar_one_or_none():
                    session.add(Product(**prod_data))
                    print(f"✅ Product created: {prod_data['title']}")
        
        await session.commit()
        print("\n🎉 Seed data complete!")


if __name__ == "__main__":
    asyncio.run(seed())

