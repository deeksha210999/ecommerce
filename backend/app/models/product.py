"""
Product Model
E-commerce products with inventory tracking.
"""

from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, Float, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class Product(Base):
    """
    Product model for e-commerce catalog.
    
    Attributes:
        id: Primary key
        title: Product name
        description: Detailed product description
        price: Product price (stored as float for simplicity)
        stock: Available inventory count
        category_id: Foreign key to category
        image_url: Path to product image
        is_active: Soft delete flag
        created_at: Creation timestamp
        updated_at: Last update timestamp
    """
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False, index=True)
    description = Column(Text, nullable=True)
    price = Column(Float, nullable=False)
    stock = Column(Integer, default=0, nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
    image_url = Column(String(500), nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    category = relationship("Category", back_populates="products")
    cart_items = relationship("CartItem", back_populates="product")
    
    def __repr__(self):
        return f"<Product(id={self.id}, title={self.title}, price={self.price})>"

