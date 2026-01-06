"""
Admin User Creation Script
Run this to create an admin user for testing.
"""

import asyncio
import sys
sys.path.insert(0, '.')

from app.database import AsyncSessionLocal, init_db
from app.models.user import User, UserRole
from app.utils.security import hash_password
from sqlalchemy import select


async def create_admin():
    """Create an admin user."""
    await init_db()
    
    async with AsyncSessionLocal() as session:
        # Check if admin already exists
        result = await session.execute(
            select(User).where(User.email == "admin@shopnest.com")
        )
        existing = result.scalar_one_or_none()
        
        if existing:
            print("Admin user already exists!")
            print(f"Email: admin@shopnest.com")
            return
        
        # Create admin user
        admin = User(
            name="Admin User",
            email="admin@shopnest.com",
            password_hash=hash_password("admin123"),
            role=UserRole.ADMIN
        )
        
        session.add(admin)
        await session.commit()
        
        print("✅ Admin user created successfully!")
        print("Email: admin@shopnest.com")
        print("Password: admin123")


if __name__ == "__main__":
    asyncio.run(create_admin())

