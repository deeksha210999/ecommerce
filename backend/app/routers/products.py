"""
Product Routes
Public product browsing and admin product management.
"""

from typing import Optional
from fastapi import APIRouter, Depends, UploadFile, File, Form
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.dependencies import get_current_admin
from app.models.user import User
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse, ProductListResponse
from app.services import product as product_service

router = APIRouter(tags=["Products"])


@router.get("/products/{product_id}", response_model=ProductResponse)
async def get_product(
    product_id: int,
    db: AsyncSession = Depends(get_db)
):
    """
    Get a single product by ID (public).
    """
    product = await product_service.get_product_by_id(db, product_id)
    return ProductResponse.model_validate(product)


@router.get("/categories/{category_id}/products", response_model=ProductListResponse)
async def get_products_by_category(
    category_id: int,
    page: int = 1,
    per_page: int = 12,
    db: AsyncSession = Depends(get_db)
):
    """
    Get paginated products for a category (public).
    """
    return await product_service.get_products_by_category(
        db, category_id, page, per_page
    )


@router.post("/products", response_model=ProductResponse)
async def create_product(
    title: str = Form(...),
    description: Optional[str] = Form(None),
    price: float = Form(...),
    stock: int = Form(0),
    category_id: int = Form(...),
    image: Optional[UploadFile] = File(None),
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_current_admin)
):
    """
    Create a new product with optional image (admin only).
    """
    data = ProductCreate(
        title=title,
        description=description,
        price=price,
        stock=stock,
        category_id=category_id
    )
    return await product_service.create_product(db, data, image)


@router.put("/products/{product_id}", response_model=ProductResponse)
async def update_product(
    product_id: int,
    title: Optional[str] = Form(None),
    description: Optional[str] = Form(None),
    price: Optional[float] = Form(None),
    stock: Optional[int] = Form(None),
    category_id: Optional[int] = Form(None),
    is_active: Optional[bool] = Form(None),
    image: Optional[UploadFile] = File(None),
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_current_admin)
):
    """
    Update a product with optional new image (admin only).
    """
    data = ProductUpdate(
        title=title,
        description=description,
        price=price,
        stock=stock,
        category_id=category_id,
        is_active=is_active
    )
    return await product_service.update_product(db, product_id, data, image)


@router.delete("/products/{product_id}")
async def delete_product(
    product_id: int,
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_current_admin)
):
    """
    Soft delete a product (admin only).
    """
    await product_service.delete_product(db, product_id)
    return {"message": "Product deleted successfully"}

