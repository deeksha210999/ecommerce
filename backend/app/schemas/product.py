"""
Product Schemas
Request and response models for product management.
"""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field
from app.schemas.category import CategoryResponse


class ProductCreate(BaseModel):
    """Schema for creating a product."""
    title: str = Field(..., min_length=2, max_length=255, description="Product title")
    description: Optional[str] = Field(None, description="Product description")
    price: float = Field(..., gt=0, description="Product price (must be positive)")
    stock: int = Field(0, ge=0, description="Available stock quantity")
    category_id: int = Field(..., description="Category ID")
    
    class Config:
        json_schema_extra = {
            "example": {
                "title": "Wireless Headphones",
                "description": "High-quality wireless headphones with noise cancellation",
                "price": 99.99,
                "stock": 50,
                "category_id": 1
            }
        }


class ProductUpdate(BaseModel):
    """Schema for updating a product."""
    title: Optional[str] = Field(None, min_length=2, max_length=255)
    description: Optional[str] = None
    price: Optional[float] = Field(None, gt=0)
    stock: Optional[int] = Field(None, ge=0)
    category_id: Optional[int] = None
    is_active: Optional[bool] = None


class ProductResponse(BaseModel):
    """Schema for product response data."""
    id: int
    title: str
    description: Optional[str]
    price: float
    stock: int
    category_id: int
    category: Optional[CategoryResponse] = None
    image_url: Optional[str]
    is_active: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class ProductListResponse(BaseModel):
    """Schema for paginated product list."""
    products: List[ProductResponse]
    total: int
    page: int
    per_page: int
    total_pages: int

