"""
Category Service
Business logic for category management.
"""

from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models.category import Category
from app.schemas.category import CategoryCreate, CategoryUpdate, CategoryResponse
from app.utils.exceptions import NotFoundError, ConflictError


async def get_all_categories(db: AsyncSession, include_inactive: bool = False) -> List[CategoryResponse]:
    """
    Get all categories.
    
    Args:
        db: Database session
        include_inactive: Include soft-deleted categories
        
    Returns:
        List of categories
    """
    query = select(Category)
    
    if not include_inactive:
        query = query.where(Category.is_active == True)
    
    query = query.order_by(Category.name)
    
    result = await db.execute(query)
    categories = result.scalars().all()
    
    return [CategoryResponse.model_validate(c) for c in categories]


async def get_category_by_id(db: AsyncSession, category_id: int) -> Category:
    """
    Get a single category by ID.
    
    Args:
        db: Database session
        category_id: Category ID
        
    Returns:
        Category object
        
    Raises:
        NotFoundError: If category not found
    """
    result = await db.execute(
        select(Category).where(Category.id == category_id)
    )
    category = result.scalar_one_or_none()
    
    if not category:
        raise NotFoundError("Category")
    
    return category


async def create_category(db: AsyncSession, data: CategoryCreate) -> CategoryResponse:
    """
    Create a new category.
    
    Args:
        db: Database session
        data: Category creation data
        
    Returns:
        Created category
        
    Raises:
        ConflictError: If slug already exists
    """
    # Check if slug already exists
    existing = await db.execute(
        select(Category).where(Category.slug == data.slug)
    )
    if existing.scalar_one_or_none():
        raise ConflictError(f"Category with slug '{data.slug}' already exists")
    
    category = Category(
        name=data.name,
        slug=data.slug,
        description=data.description
    )
    
    db.add(category)
    await db.commit()
    await db.refresh(category)
    
    return CategoryResponse.model_validate(category)


async def update_category(
    db: AsyncSession, 
    category_id: int, 
    data: CategoryUpdate
) -> CategoryResponse:
    """
    Update a category.
    
    Args:
        db: Database session
        category_id: Category ID
        data: Update data
        
    Returns:
        Updated category
        
    Raises:
        NotFoundError: If category not found
        ConflictError: If new slug already exists
    """
    category = await get_category_by_id(db, category_id)
    
    # Check slug uniqueness if being updated
    if data.slug and data.slug != category.slug:
        existing = await db.execute(
            select(Category).where(Category.slug == data.slug)
        )
        if existing.scalar_one_or_none():
            raise ConflictError(f"Category with slug '{data.slug}' already exists")
    
    # Update fields
    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(category, field, value)
    
    await db.commit()
    await db.refresh(category)
    
    return CategoryResponse.model_validate(category)


async def delete_category(db: AsyncSession, category_id: int) -> None:
    """
    Soft delete a category.
    
    Args:
        db: Database session
        category_id: Category ID
        
    Raises:
        NotFoundError: If category not found
    """
    category = await get_category_by_id(db, category_id)
    category.is_active = False
    
    await db.commit()

