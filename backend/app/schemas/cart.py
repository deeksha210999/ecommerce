"""
Cart Schemas
Request and response models for shopping cart.
"""

from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field


class CartItemAdd(BaseModel):
    """Schema for adding item to cart."""
    product_id: int = Field(..., description="Product ID to add")
    qty: int = Field(1, ge=1, description="Quantity to add")
    
    class Config:
        json_schema_extra = {
            "example": {
                "product_id": 1,
                "qty": 2
            }
        }


class CartItemUpdate(BaseModel):
    """Schema for updating cart item quantity."""
    item_id: int = Field(..., description="Cart item ID")
    qty: int = Field(..., ge=1, description="New quantity")
    
    class Config:
        json_schema_extra = {
            "example": {
                "item_id": 1,
                "qty": 3
            }
        }


class CartItemProductResponse(BaseModel):
    """Product info within cart item."""
    id: int
    title: str
    price: float
    stock: int
    image_url: Optional[str]
    
    class Config:
        from_attributes = True


class CartItemResponse(BaseModel):
    """Schema for cart item response data."""
    id: int
    product_id: int
    qty: int
    product: CartItemProductResponse
    subtotal: float = 0
    
    class Config:
        from_attributes = True


class CartResponse(BaseModel):
    """Schema for full cart response."""
    id: int
    items: List[CartItemResponse]
    total_items: int = 0
    total_amount: float = 0
    created_at: datetime
    
    class Config:
        from_attributes = True

