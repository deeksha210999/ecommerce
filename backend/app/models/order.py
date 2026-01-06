"""
Order and OrderItem Models
Order management with status tracking.
"""

import enum
from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, Text, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from app.database import Base


class OrderStatus(str, enum.Enum):
    """Order status enumeration for tracking."""
    PLACED = "placed"
    CONFIRMED = "confirmed"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


class Order(Base):
    """
    Order model - completed purchases.
    
    Attributes:
        id: Primary key
        user_id: Foreign key to user
        total_amount: Order total at time of purchase
        status: Current order status
        address: Shipping address
        created_at: Order placement timestamp
    """
    __tablename__ = "orders"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    total_amount = Column(Float, nullable=False)
    status = Column(Enum(OrderStatus), default=OrderStatus.PLACED, nullable=False)
    address = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationships
    user = relationship("User", back_populates="orders")
    items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Order(id={self.id}, user_id={self.user_id}, status={self.status})>"


class OrderItem(Base):
    """
    OrderItem model - snapshot of product at purchase time.
    
    Note: We store product details at purchase time because
    product info may change after order is placed.
    
    Attributes:
        id: Primary key
        order_id: Foreign key to order
        product_id: Reference to original product
        title: Product title at purchase
        price_at_purchase: Price at time of purchase
        qty: Quantity ordered
    """
    __tablename__ = "order_items"
    
    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False)
    product_id = Column(Integer, nullable=False)  # Reference only, not FK (product may be deleted)
    title = Column(String(255), nullable=False)
    price_at_purchase = Column(Float, nullable=False)
    qty = Column(Integer, nullable=False)
    
    # Relationships
    order = relationship("Order", back_populates="items")
    
    def __repr__(self):
        return f"<OrderItem(id={self.id}, title={self.title}, qty={self.qty})>"

