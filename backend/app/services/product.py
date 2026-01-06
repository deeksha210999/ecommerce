"""
Product Service
Business logic for product management.
"""

import os
import uuid
import aiofiles
from math import ceil
from typing import Optional
from fastapi import UploadFile
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from sqlalchemy.orm import selectinload

from app.models.product import Product
from app.models.category import Category
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse, ProductListResponse
from app.utils.exceptions import NotFoundError, BadRequestError
from app.config import get_settings

settings = get_settings()

# Allowed image extensions
ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp"}


async def save_product_image(file: UploadFile) -> str:
    """
    Save uploaded product image to disk.
    
    Args:
        file: Uploaded file
        
    Returns:
        Relative path to saved image
        
    Raises:
        BadRequestError: If file type not allowed or too large
    """
    # Validate file extension
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise BadRequestError(f"File type not allowed. Allowed: {', '.join(ALLOWED_EXTENSIONS)}")
    
    # Generate unique filename
    unique_name = f"{uuid.uuid4()}{ext}"
    file_path = os.path.join(settings.UPLOAD_DIR, unique_name)
    
    # Ensure upload directory exists
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    
    # Read and validate file size
    content = await file.read()
    if len(content) > settings.MAX_FILE_SIZE:
        raise BadRequestError(f"File too large. Maximum size: {settings.MAX_FILE_SIZE // 1024 // 1024}MB")
    
    # Save file
    async with aiofiles.open(file_path, 'wb') as f:
        await f.write(content)
    
    return f"/{file_path}"


async def get_product_by_id(
    db: AsyncSession, 
    product_id: int,
    include_inactive: bool = False
) -> Product:
    """
    Get a single product by ID.
    
    Args:
        db: Database session
        product_id: Product ID
        include_inactive: Include soft-deleted products
        
    Returns:
        Product object
        
    Raises:
        NotFoundError: If product not found
    """
    query = select(Product).where(Product.id == product_id).options(
        selectinload(Product.category)
    )
    
    if not include_inactive:
        query = query.where(Product.is_active == True)
    
    result = await db.execute(query)
    product = result.scalar_one_or_none()
    
    if not product:
        raise NotFoundError("Product")
    
    return product


async def get_products_by_category(
    db: AsyncSession,
    category_id: int,
    page: int = 1,
    per_page: int = 12
) -> ProductListResponse:
    """
    Get paginated products for a category.
    
    Args:
        db: Database session
        category_id: Category ID
        page: Page number (1-indexed)
        per_page: Items per page
        
    Returns:
        Paginated product list
        
    Raises:
        NotFoundError: If category not found
    """
    # Verify category exists
    cat_result = await db.execute(
        select(Category).where(
            Category.id == category_id,
            Category.is_active == True
        )
    )
    if not cat_result.scalar_one_or_none():
        raise NotFoundError("Category")
    
    # Count total products
    count_query = select(func.count(Product.id)).where(
        Product.category_id == category_id,
        Product.is_active == True
    )
    total_result = await db.execute(count_query)
    total = total_result.scalar()
    
    # Fetch paginated products
    offset = (page - 1) * per_page
    query = (
        select(Product)
        .where(Product.category_id == category_id, Product.is_active == True)
        .options(selectinload(Product.category))
        .order_by(Product.created_at.desc())
        .offset(offset)
        .limit(per_page)
    )
    
    result = await db.execute(query)
    products = result.scalars().all()
    
    return ProductListResponse(
        products=[ProductResponse.model_validate(p) for p in products],
        total=total,
        page=page,
        per_page=per_page,
        total_pages=ceil(total / per_page) if total > 0 else 1
    )


async def create_product(
    db: AsyncSession,
    data: ProductCreate,
    image: Optional[UploadFile] = None
) -> ProductResponse:
    """
    Create a new product.
    
    Args:
        db: Database session
        data: Product creation data
        image: Optional product image
        
    Returns:
        Created product
        
    Raises:
        NotFoundError: If category not found
    """
    # Verify category exists
    cat_result = await db.execute(
        select(Category).where(Category.id == data.category_id)
    )
    if not cat_result.scalar_one_or_none():
        raise NotFoundError("Category")
    
    # Handle image upload
    image_url = None
    if image:
        image_url = await save_product_image(image)
    
    product = Product(
        title=data.title,
        description=data.description,
        price=data.price,
        stock=data.stock,
        category_id=data.category_id,
        image_url=image_url
    )
    
    db.add(product)
    await db.commit()
    await db.refresh(product)
    
    # Load category relationship
    await db.refresh(product, ["category"])
    
    return ProductResponse.model_validate(product)


async def update_product(
    db: AsyncSession,
    product_id: int,
    data: ProductUpdate,
    image: Optional[UploadFile] = None
) -> ProductResponse:
    """
    Update a product.
    
    Args:
        db: Database session
        product_id: Product ID
        data: Update data
        image: Optional new product image
        
    Returns:
        Updated product
        
    Raises:
        NotFoundError: If product or category not found
    """
    product = await get_product_by_id(db, product_id, include_inactive=True)
    
    # Verify new category if being updated
    if data.category_id:
        cat_result = await db.execute(
            select(Category).where(Category.id == data.category_id)
        )
        if not cat_result.scalar_one_or_none():
            raise NotFoundError("Category")
    
    # Handle image upload
    if image:
        product.image_url = await save_product_image(image)
    
    # Update fields
    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(product, field, value)
    
    await db.commit()
    await db.refresh(product)
    await db.refresh(product, ["category"])
    
    return ProductResponse.model_validate(product)


async def delete_product(db: AsyncSession, product_id: int) -> None:
    """
    Soft delete a product.
    
    Args:
        db: Database session
        product_id: Product ID
        
    Raises:
        NotFoundError: If product not found
    """
    product = await get_product_by_id(db, product_id, include_inactive=True)
    product.is_active = False
    
    await db.commit()

