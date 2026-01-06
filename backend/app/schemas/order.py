"""
Order Schemas
Request and response models for order management.
"""

from datetime import datetime
from typing import List
from pydantic import BaseModel, Field
from app.models.order import OrderStatus


class OrderCreate(BaseModel):
    """Schema for creating an order (checkout)."""
    address: str = Field(..., min_length=10, max_length=500, description="Shipping address")
    
    class Config:
        json_schema_extra = {
            "example": {
                "address": "123 Main Street, Apt 4B, New York, NY 10001, USA"
            }
        }


class OrderStatusUpdate(BaseModel):
    """Schema for updating order status (admin)."""
    status: OrderStatus = Field(..., description="New order status")
    
    class Config:
        json_schema_extra = {
            "example": {
                "status": "confirmed"
            }
        }


class OrderItemResponse(BaseModel):
    """Schema for order item response data."""
    id: int
    product_id: int
    title: str
    price_at_purchase: float
    qty: int
    subtotal: float = 0
    
    class Config:
        from_attributes = True


class OrderUserResponse(BaseModel):
    """User info within order (for admin view)."""
    id: int
    name: str
    email: str
    
    class Config:
        from_attributes = True


class OrderResponse(BaseModel):
    """Schema for order response data."""
    id: int
    user_id: int
    total_amount: float
    status: OrderStatus
    address: str
    items: List[OrderItemResponse]
    created_at: datetime
    user: OrderUserResponse = None
    
    class Config:
        from_attributes = True


class OrderListResponse(BaseModel):
    """Schema for paginated order list."""
    orders: List[OrderResponse]
    total: int
    page: int
    per_page: int
    total_pages: int

