"""
Cart Routes
Shopping cart management for authenticated users.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.schemas.cart import CartItemAdd, CartItemUpdate, CartResponse
from app.services import cart as cart_service

router = APIRouter(prefix="/cart", tags=["Cart"])


@router.get("", response_model=CartResponse)
async def get_cart(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user)
):
    """
    Get current user's cart with items.
    """
    return await cart_service.get_cart(db, user)


@router.post("/add", response_model=CartResponse)
async def add_to_cart(
    data: CartItemAdd,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user)
):
    """
    Add product to cart.
    If product already in cart, quantity is added.
    """
    return await cart_service.add_to_cart(db, user, data)


@router.put("/update", response_model=CartResponse)
async def update_cart_item(
    data: CartItemUpdate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user)
):
    """
    Update cart item quantity.
    """
    return await cart_service.update_cart_item(db, user, data)


@router.delete("/remove/{item_id}", response_model=CartResponse)
async def remove_from_cart(
    item_id: int,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user)
):
    """
    Remove item from cart.
    """
    return await cart_service.remove_from_cart(db, user, item_id)

